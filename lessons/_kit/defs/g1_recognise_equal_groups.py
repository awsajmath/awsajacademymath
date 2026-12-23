"""G1 · Recognise equal groups (support block; WRM Year 2 content).
Sources: WRM Y2 Spring Block 2 Step 1 teaching slides, worksheet, true or false, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: counters in plates, cubes joined or spread out (the look
does not change the number), letter-labeled sets for multiple choice. No × symbol, no "times", no addition yet.
Helpers here (grp, sets, rod_row, nline10, hand) are shared by g1_add_equal_groups and g1_divide_by_10 (yb29)."""
import svg
from defs._yb15 import poly as _poly
from lessons import BOX, SBOX, yes_no, _gd
from defs._yb02 import eq, eqs, calc, picks, W, guides, plates, DRAW, RED, GRN, YEL, BLUE

_F = 'font-family="Andika, sans-serif"'
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
EQ_UNEQ = '<p class="frame"><span class="pick">Equal</span> <span class="pick">Unequal</span></p>'
_POS = {
    0: [], 1: [(.5, .5)], 2: [(.3, .5), (.7, .5)], 3: [(.29, .66), (.5, .3), (.71, .66)],
    4: [(.31, .31), (.69, .31), (.31, .69), (.69, .69)], 5: [(.27, .27), (.73, .27), (.5, .5), (.27, .73), (.73, .73)],
    6: [(.27, .25), (.73, .25), (.27, .5), (.73, .5), (.27, .75), (.73, .75)],
}


def _wr(s):
    return s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _group(x0, y0, S, n, r, color, style="dice"):
    """one group: a plate (circle) with n counters. style "dice" (pattern), "line" (cubes joined in a row),
    "spread" (counters far apart), "empty" (an empty plate to draw in)."""
    b = f'<circle cx="{x0 + S / 2}" cy="{y0 + S / 2}" r="{S / 2}" fill="#fff8e1" stroke="#222" stroke-width="2.2"/>'
    if style == "line":
        c = 2 * r
        x = x0 + S / 2 - n * c / 2
        for i in range(n):
            b += f'<rect x="{x + i * c}" y="{y0 + S / 2 - r}" width="{c}" height="{c}" fill="{color}" stroke="#222" stroke-width="1.6"/>'
        return b
    if style == "spread":
        pts = [(.22, .3), (.78, .7), (.25, .75), (.75, .27), (.5, .5), (.5, .18)][:n]
    elif n <= 6:
        pts = _POS[n]
    else:                                                   # 7 to 10: two columns of 5
        pts = [(.36 if i < 5 else .64, .16 + (i % 5) * .17) for i in range(n)]
    rr = r if n <= 6 else r * .72
    for fx, fy in pts:
        b += f'<circle cx="{x0 + fx * S}" cy="{y0 + fy * S}" r="{rr}" fill="{color}" stroke="#222" stroke-width="1.3"/>'
    return b


def grp(counts, r=12, per_row=5, gap=16, color=BLUE, styles=None, write=False, S=None):
    """plates side by side: counts = [3, 3, 2, 3] (None = an empty plate to draw in)."""
    S = S or (4.6 * r + 14 if max(c or 0 for c in counts) <= 4 else 5 * r + 18)
    body = ""
    for g, n in enumerate(counts):
        x0 = 4 + (g % per_row) * (S + gap)
        y0 = 4 + (g // per_row) * (S + gap)
        st = (styles[g] if styles else "dice") if n is not None else "dice"
        body += _group(x0, y0, S, n or 0, r, color, st)
    cols = min(len(counts), per_row); rows = (len(counts) + per_row - 1) // per_row
    s = svg._svg(8 + cols * S + (cols - 1) * gap, 8 + rows * S + (rows - 1) * gap, body)
    return _wr(s) if write or None in counts else s


def sets(options, r=9, gap=34, color=BLUE, letters="ABCD"):
    """letter-labeled picture sets for multiple choice: options = [[4, 4, 4], [3, 3, 1], ...]."""
    S = 4.6 * r + 12
    body, x, H = "", 4, 0
    for k, counts in enumerate(options):
        w = len(counts) * S + (len(counts) - 1) * 8
        body += (f'<rect x="{x - 2}" y="2" width="{w + 4}" height="{S + 44}" rx="10" fill="none" stroke="#999" stroke-width="1.6"/>'
                 f'<text x="{x + w / 2}" y="30" {_F} font-size="26" font-weight="700" text-anchor="middle">{letters[k]}</text>')
        for g, n in enumerate(counts):
            body += _group(x + g * (S + 8), 38, S, n, r, color)
        x += w + gap
        H = S + 48
    return svg._svg(x - gap + 6, H, body)


def rod_row(n, s=15, gap=12, color="#f2c300"):
    """n tens rods (10 cubes each) standing side by side."""
    body = ""
    for i in range(n):
        x = 4 + i * (s + gap)
        for j in range(10):
            body += f'<rect x="{x}" y="{4 + j * s}" width="{s}" height="{s}" fill="{color}" stroke="#222" stroke-width="1.3"/>'
    return svg._svg(8 + n * s + (n - 1) * gap, 8 + 10 * s, body)


def tens_rows(n, r=8, gap=21, color=RED, ring=True):
    """n rows of 10 counters, each row ringed: n groups of 10."""
    body = ""
    for i in range(n):
        y = 10 + r + i * (2 * r + 16)
        if ring:
            body += f'<rect x="3" y="{y - r - 5}" width="{10 + 9 * gap + 2 * r}" height="{2 * r + 10}" rx="{r + 5}" fill="none" stroke="#1f5fbf" stroke-width="2"/>'
        for j in range(10):
            body += f'<circle cx="{8 + r + j * gap}" cy="{y}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.2"/>'
    return svg._svg(16 + 9 * gap + 2 * r, 12 + n * (2 * r + 16), body)


def nline10(to=90, unit=40, jumps=0, fs=26, blanks=()):
    """0 to `to` marked in 10s; `jumps` arcs of 10 from 0; blanks = labels left as boxes to write."""
    y = 70
    n = to // 10
    X = lambda v: 22 + v / 10 * unit
    body = f'<line x1="10" y1="{y}" x2="{X(to) + 12}" y2="{y}" stroke="#222" stroke-width="2.5"/>'
    for i in range(n + 1):
        v = i * 10
        body += f'<line x1="{X(v)}" y1="{y - 10}" x2="{X(v)}" y2="{y + 10}" stroke="#222" stroke-width="2.4"/>'
        if v in blanks:
            body += f'<rect x="{X(v) - 17}" y="{y + 14}" width="34" height="28" rx="4" fill="white" stroke="#222" stroke-width="1.8"/>'
        else:
            body += f'<text x="{X(v)}" y="{y + 16 + fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
    for i in range(jumps):
        x1, x2 = X(i * 10), X((i + 1) * 10)
        body += (f'<path d="M{x1},{y - 6} Q{(x1 + x2) / 2},{y - 46} {x2},{y - 6}" fill="none" stroke="{RED}" stroke-width="2.5"/>'
                 f'<polygon points="{x2},{y - 5} {x2 - 8},{y - 14} {x2 + 1},{y - 15}" fill="{RED}"/>')
    s = svg._svg(X(to) + 26, y + 24 + fs, body)
    return _wr(s) if blanks else s


def hand(x, y, s=1.0):
    """a simple open hand with 5 fingers."""
    c = "#f6cf9a"
    b = f'<rect x="{x}" y="{y + 40 * s}" width="{50 * s}" height="{46 * s}" rx="{14 * s}" fill="{c}" stroke="#222" stroke-width="1.8"/>'
    for i, (dx, h) in enumerate(((2, 34), (13, 44), (25, 46), (37, 40))):
        b += f'<rect x="{x + dx * s}" y="{y + (46 - h) * s}" width="{10 * s}" height="{(h + 4) * s}" rx="{5 * s}" fill="{c}" stroke="#222" stroke-width="1.6"/>'
    b += f'<rect x="{x - 16 * s}" y="{y + 44 * s}" width="{24 * s}" height="{10 * s}" rx="{5 * s}" fill="{c}" stroke="#222" stroke-width="1.6" transform="rotate(-35 {x} {y + 50 * s})"/>'
    return b


def hands(n, s=1.2, gap=26):
    body = "".join(hand(22 * s + i * (50 * s + gap), 6, s) for i in range(n))
    return svg._svg(22 * s + n * (50 * s + gap), 100 * s + 12, body)


EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
STEM3 = eq("{B} equal groups of {B}") + eq("{B} altogether")
STEM2 = eq("{B} equal groups of {B}")

L = dict(
    id="G1_Recognise_equal_groups", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "objects", "numbertrack"],
    grade="Grade 1",
    title="Recognize equal groups",
    slug="g1-recognise-equal-groups",  # old title "Recognise equal groups" (UK spelling): the slug keeps the live URL
    ican="I can tell if groups are equal and describe them.",
    ccss="3.OA.A.1",
    wrm="WRM Year 2 · Spring Block 2 · Step 1",
    warm_domains=["Add", "Place value", "Counting", "Shape"],
    warm=[],
    prereq=[
        dict(q=f'Count the counters.<div class="vis">{grp([5], r=13)}</div>' + eq("{B}"), a="5", slide="How many counters are on the plate?"),
        dict(q='Count in 3s.<div class="vis">' + svg.track(["3", "6", "9", "", ""], w=48, h=40) + '</div>', a="12, 15",
             slide="Count in 3s: 3, 6, 9, ___, ___"),
        dict(q=f'Count each plate. The <b>same</b> number? Circle.<div class="vis">{grp([4, 4], r=12, color=RED)}</div>' + yes_no(),
             a="Yes (4 and 4)", slide="Do the plates have the same number?"),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("unequal", "not the same number"), ("in each group", "inside one group")],
        svg=svg.side_by_side(grp([6, 6, 6], r=10), grp([3, 3, 2, 3], r=11, color=RED), gap=40),
        rule="Count each group. The same number in every group? The groups are equal. One group is different? The groups are unequal.",
        stem="There are ___ equal groups. There are ___ in each group. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Circle equal or unequal.", svg=grp([3, 3, 2, 3], r=13, color=RED),
             work=EQ_UNEQ + eq("One group has {B}."), a="Unequal. One group has 2.",
             notes="DO: Point and count each plate: 3, 3, 2, 3. SAY: 'One plate has 2. Not the same. The groups are unequal.'"),
        dict(prompt="Complete the sentences.", svg=grp([4, 4, 4], r=14), work=STEM3, a="3 equal groups · 4 in each group · 12 altogether",
             notes="THINK ALOUD: 'How many groups? 3. How many in each group? 4. Count them all: 12. There are 3 equal groups. There are 4 in each group. There are 12 altogether.'"),
    ],
    wedo=[
        dict(prompt="The groups look different. Circle equal or unequal.", svg=grp([2, 2, 2, 2, 2], r=13, color=GRN, styles=["dice", "line", "spread", "dice", "line"], S=90),
             work=EQ_UNEQ + eq("{B} in each group"), a="Equal. There are 2 in each group.",
             notes="ASK: 'Do they look the same? No. Count each group: 2, 2, 2, 2, 2.' SAY: 'The look does not matter. The number matters. Equal.'"),
        dict(prompt="Draw the missing group. Make the groups equal.", svg=grp([3, 3, 3, None], r=13, color=YEL),
             work=eq("{B} groups of {B}"), a="Draw 3 in the empty plate · 4 groups with 3 in each group",
             notes="ASK: 'How many in each full plate? 3.' Partners draw 3 dots in the empty plate. Choral: '4 groups with 3 in each group.'"),
        dict(prompt="Which group is <b>not</b> equal to the others? Circle the letter.", svg=sets([[5], [5], [4], [5]], r=10),
             work=picks("A", "B", "C", "D"), a="C (4, the others have 5)",
             notes="Count each plate with the class: 5, 5, 4, 5. ASK: 'Which one is different?' C. 'How do you know?'"),
        dict(prompt="Jassim says: “I see 5 equal groups of 2.” Circle true or false.", svg=grp([5, 5], r=14, color=RED),
             work=TF + eq("{B} equal groups of {B}"), a="False. There are 2 equal groups of 5.",
             notes="ASK: 'How many plates? 2. How many on each? 5.' SAY: 'Jassim swapped them. It is 2 equal groups of 5.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentences.", svg=grp([2, 2, 2, 2], r=14), work=STEM2, a="4 equal groups · 2 in each group"),
        dict(stars=1, prompt="Complete the sentences.", svg=grp([5, 5, 5], r=13, color=RED), work=STEM3, a="3 · 5 · 15 altogether"),
        dict(stars=1, prompt="Draw the missing group. Make the groups equal.", svg=grp([2, 2, None, 2, 2], r=13, color=GRN),
             work=eq("{B} groups of {B}"), a="Draw 2 · 5 groups with 2 in each group"),
        dict(stars=2, prompt="Circle all the sets of equal groups.", svg=sets([[4, 4, 4], [3, 3, 1], [2, 2, 2, 2]], r=8, gap=26),
             work=picks("A", "B", "C"), a="A and C"),
        dict(stars=2, prompt="2 equal groups. 4 in each group. Circle the picture.", svg=sets([[4, 4], [2, 2, 2, 2], [4, 2]], r=8, gap=26),
             work=picks("A", "B", "C"), a="A"),
        dict(stars=2, prompt="Draw 2 equal groups of 5.", work=DRAW + eq("{B} altogether"), a="2 circles with 5 in each · 10 altogether"),
        dict(stars=3, prompt="4 groups of 2. 2 groups of 4. They have the same number altogether. Circle true or false.",
             svg=svg.stack(grp([2, 2, 2, 2], r=11), grp([4, 4], r=11, color=RED), gap=16),
             work=TF + eq("Both have {B}."), a="True. Both have 8 altogether."),
        dict(stars=3, prompt="Are the groups equal? Explain why.", svg=grp([5, 5, 4], r=13, color=YEL),
             work=yes_no() + eq("One group has {B}."), a="No. One group has 4. The others have 5."),
    ],
    exit=[
        dict(wide=True, prompt="Draw 3 equal groups of 2. Complete the sentences.", work=DRAW + STEM3, a="3 circles with 2 in each · 3 · 2 · 6"),
        dict(wide=True, prompt="One group is joined. One is spread out. Circle equal or unequal.", svg=grp([3, 3], r=15, color=GRN, styles=["line", "spread"], S=112),
             work=EQ_UNEQ + eq("{B} in each group"), a="Equal. There are 3 in each group."),
    ],
)

for _k, _i in (("ido", 0), ("ido", 1), ("wedo", 0), ("wedo", 2), ("wedo", 3), ("youdo", 3), ("youdo", 4), ("youdo", 6)):
    L[_k][_i]["wide"] = True

L["student_intro"] = "In this lesson we will find equal groups. Equal groups have the same number in each group."

L["warm4"] = [
    W(calc("7 + 3"), "10", "7 + 3 = ___", "Add", "fluency", calc=True),
    W(f'Circle the <b>greater</b> number.{picks(46, 64)}', "64", "Circle the greater number: 46 or 64.", "Place value", "last week"),
    W('Count in 2s.<div class="vis">' + svg.track(["2", "4", "6", "", ""], w=48, h=40) + '</div>', "8, 10", "Count in 2s: 2, 4, 6, ___, ___", "Counting", "last month"),
    W(f'Count the sides.<div class="vis">{_poly(5, r=50)}</div>' + eq("{B} sides"), "5", "Count the sides of the shape.", "Shape", "last term"),
]

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 1 · Recognize equal groups"
L["guide_url"] = "https://drive.google.com/file/d/1S0j2hBNdcNiylsgMfwYtinCyLFyeATrL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equal groups have the same number in each group: “There are ___ equal groups. There are ___ in each group. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> count each group. The number matters, not how the group looks.</div>
<h4>Key model</h4><p>Counters on plates (circled groups), cubes joined or spread out.</p>
<h4>Avoid</h4><p>The × symbol, the word “times” and addition sentences (later steps). Say “groups of”, never “lots of”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), compare numbers (last week), count in 2s (last month), shape (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a small group: 5.</li><li>Count in 3s: 12, 15.</li><li>Find 2 plates with the same number.</li></ul>
<div class="dnm"><b>Gate:</b> if counting a group one by one is not secure, stay here. Share 8 cubes “one for you, one for you” and count each pile: 4 and 4.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = the same number in each</li><li><b>unequal</b> = not the same</li><li><b>in each group</b> = inside one group</li></ul>
<h4>Teacher words</h4><ul><li>“Are the groups equal or unequal? How do you know?”</li><li>“Count each group. Is the number the same?”</li><li>“Does it matter if the groups look different?”</li></ul>
<h4>Routine</h4><p>See it, touch it, count it, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Equal or unequal: count every group.</li><li>How many groups, how many in each, how many altogether.</li></ol>
<h4>Watch for</h4><ul><li><b>Judging by the look:</b> “Count each group.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts each group aloud; B says “equal” or “unequal” and why. Swap.</p>
<h4>Watch for</h4><ul><li><b>Says spread-out groups are unequal:</b> count them: 2 each, equal.</li><li><b>Swaps groups and in each (Jassim):</b> “How many plates? Now how many on ONE plate?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and paper plates on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: recognize, complete and describe equal groups. Leave the ★★★ “same total” and “explain why” problems until counting each group is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Draw 3 equal groups of 2: 3, 2, 6. Shows: makes and describes equal groups.</li><li>Joined and spread groups of 3: equal. Shows: beats the look distractor.</li></ul>
<h4>Show call</h4><p>Jassim: “I see 5 equal groups of 2” beside 2 plates of 5. “Is Jassim correct? How do you know?” (No: 2 equal groups of 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ equal groups. There are ___ in each group. There are ___ altogether.”</p><h4>Support</h4><p>Counters, cubes, paper plates or hoops.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes and a number track.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal groups, unequal, in each group.",
    point="Equal groups have the same number in each group. We check by counting each group, because the look can trick us.",
    ell="Pre-teach 3 words with plates and cubes. Show 2 plates of 3: chorus “equal”. Move 1 cube: chorus “unequal”.",
    student="“There are ___ equal groups. There are ___ in each group. There are ___ altogether.” Rehearse: choral, partner, on your own.",
    tier2="Real cubes on paper plates first. Start with 2 groups, then more.")

guides(L, "prereq", [
    _gd(intro="In this problem we count the counters on one plate.", steps=["Touch each counter.", "Say one number for each.", "Write 5."],
        tools=[{"k": "counters", "n": 5}], point="Count a group one by one: every judgment today needs this.", say="“Touch and count.”",
        ell="Frame: “There are ___ counters.”", tier2="Move each counter as you count it.", watch="Counting one twice. Response: “Move it as you count.”",
        stuck="Gate: if one-by-one counting is not secure, run the share-8-cubes pre-teach first."),
    _gd(intro="In this problem we count in 3s.", steps=["Say 3, 6, 9.", "Add 3 more: 12.", "3 more: 15."],
        tools=[{"k": "numbertrack", "from": 0, "to": 15, "hide": [12, 15]}], point="Counting in steps helps count equal groups.",
        say="“3, 6, 9, what comes next?”", ell="Clap on each 3s number.", tier2="Use 3-cube towers and count them.",
        watch="Writing 10, 11 (counting in 1s). Response: “Jump 3 each time.”"),
    _gd(intro="In this problem we check if 2 plates have the same number.", steps=["Count the first plate: 4.", "Count the second plate: 4.", "Same: circle Yes."],
        tools=[EG(2, 4)], point="The same number is the idea of equal.", say="“Do the plates have the same number?”",
        ell="Frame: “Both plates have ___.”", tier2="Put real counters on 2 plates.", watch="Saying No because the counters look different. Response: “Count each plate.”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we decide: equal or unequal?", steps=["Count each plate: 3, 3, 2, 3.", "One plate has 2.", "Not the same: unequal."],
        tools=[{"k": "counters", "n": 11}], point="Equal means every group has the same number. One different group makes them unequal.",
        say="“Count each group. Is the number the same?”", student="“The groups are unequal because one group has 2.”",
        ell="Thumbs up for equal, down for unequal, then the frame.", tier2="Real plates and cubes: count each plate.",
        watch="Saying equal after looking, not counting. Response: “Point and count each plate.”"),
    _gd(intro="In this problem we describe 3 equal groups of 4.", steps=["Count the plates: 3 groups.", "Count one plate: 4 in each.", "Count all: 12 altogether.", "Say the 3 sentences."],
        tools=[EG(3, 4)], point="Groups first, then in each, then altogether: the 3 numbers tell the whole story.",
        say="“How many groups? How many in each? How many altogether?”", student="“There are 3 equal groups. There are 4 in each group. There are 12 altogether.”",
        ell="Point to the plates for “groups”, inside one plate for “in each”, a big circle gesture for “altogether”.", tier2="Cover all but one plate to find “in each”.",
        watch="Writing 12 for in each. Response: “In each group first. Look at ONE plate.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem the groups look different.", steps=["Count each group: 2, 2, 2, 2, 2.", "All the same number.", "Equal: 2 in each group."],
        tools=[EG(5, 2)], point="The look does not change the number. 2 cubes joined and 2 cubes apart are both 2.",
        say="“Does the look change the number?”", student="“The groups are equal because each has 2.”",
        ell="Frame: “It looks different, but it is still ___.”", tier2="Join 2 cubes, then pull them apart: count again, still 2.",
        watch="Saying unequal because they look different. Response: “Count. Is it still 2?”"),
    _gd(intro="In this problem we draw a missing group.", steps=["Count a full plate: 3.", "Draw 3 in the empty plate.", "4 groups with 3 in each group."],
        tools=[EG(4, 3)], point="To make groups equal, every group gets the same number.", say="“How many must go in the empty plate?”",
        student="“There are 4 groups with 3 in each group.”", ell="Frame: “I drew ___ because each group has ___.”",
        tier2="Put 3 cubes on a real plate first.", watch="Drawing 4 (the number of groups). Response: “How many on each full plate?”"),
    _gd(intro="In this problem we find the group that is not equal.", steps=["Count A, B, C, D: 5, 5, 4, 5.", "C has 4.", "Circle C."],
        tools=[{"k": "counters", "n": 19}], point="Assessment format: choose 1 of 4. Count every option before you choose.",
        say="“Which one is different? How do you know?”", student="“C is not equal because it has 4, not 5.”",
        ell="Read the letters aloud together: A, B, C, D.", tier2="Cover all but one picture at a time.",
        watch="Choosing the first one that looks odd. Response: “Count all 4 first.”"),
    _gd(intro="In this problem we check Jassim's words.", steps=["Count the plates: 2.", "Count one plate: 5.", "2 equal groups of 5: False."],
        tools=[EG(2, 5)], point="The first number is how many groups; the second is how many in each.",
        say="“How many plates? How many on each plate?”", student="“Jassim is wrong. There are 2 equal groups of 5.”",
        ell="Teach “true” and “false” with thumbs. Frame: “There are ___ equal groups of ___.”", tier2="Build it with 2 plates and 10 cubes.",
        watch="Circling True. Response: “Count the plates. Are there 5 plates?”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we describe 4 groups of 2.", steps=["1. Count the plates: the groups.", "2. Count one plate: in each.", "3. Write 4 and 2."],
        tools=[EG(4, 2)], point="Groups, then in each.", tell="“Count the plates first. Then look inside one plate.”",
        ell="Frame: “There are ___ equal groups.”", tier2="Touch each plate as you count.", watch="Writing 8 groups. Response: “Count the plates, not the counters.”"),
    _gd(intro="In this problem we describe 3 groups of 5 and find how many altogether.", steps=["1. 3 plates: 3 groups.", "2. 5 on each plate.", "3. Count in 5s: 5, 10, 15."],
        tools=[EG(3, 5)], point="Count in 5s for altogether: equal groups let us count in steps.", tell="“Count in 5s, not 1s.”",
        ell="Frame: “There are ___ altogether.”", tier2="Count in 1s if needed, touching each counter.", watch="Writing 5 altogether. Response: “All the counters, every plate.”"),
    _gd(intro="In this problem we draw a missing group.", steps=["1. Count a full plate: 2.", "2. Draw 2 in the empty plate.", "3. Count the plates: 5."],
        tools=[EG(5, 2)], point="Equal groups need the same number in every group.", tell="“Look at the full plates first.”",
        ell="Frame: “I drew ___.”", tier2="Put 2 cubes on a real plate first.", watch="Drawing 1. Response: “Is it the same as the others?”"),
    _gd(intro="In this problem we circle all the sets of equal groups.", steps=["1. Count every plate in A: 4, 4, 4.", "2. B: 3, 3, 1. C: 2, 2, 2, 2.", "3. Circle A and C."],
        tools=[{"k": "counters", "n": 12}], point="★★ Assessment format: “circle all”. There can be more than one answer.",
        tell="“Circle all means there may be 2 or more answers. Check every set.”", ell="Pre-teach “circle all”.",
        tier2="Do one set at a time; cover the others.", watch="Circling only A. Response: “Check C too.”"),
    _gd(intro="In this problem we find the picture for the words.", steps=["1. Read: 2 groups, 4 in each.", "2. A: 2 plates of 4. B: 4 plates of 2. C: 4 and 2.", "3. Circle A."],
        tools=[EG(2, 4)], point="★★ Match words to a picture: groups first, then in each.", tell="“Count the plates. Then count inside.”",
        ell="Read the words twice, pointing.", tier2="Build 2 groups of 4 with cubes first.", watch="Choosing B (4 groups of 2). Response: “How many plates in B?”"),
    _gd(intro="In this problem we draw 2 equal groups of 5.", steps=["1. Draw 2 circles.", "2. Draw 5 dots in each.", "3. Count all: 10."],
        tools=[EG(2, 5)], point="★★ Make equal groups: groups first, then fill each one.", tell="“Draw the circles first. Then 5 in each.”",
        ell="Frame: “I drew 2 equal groups of 5.”", tier2="Draw the circles for them.", watch="Drawing 5 groups of 2. Response: “How many circles? 2.”"),
    _gd(intro="In this problem we compare 4 groups of 2 and 2 groups of 4.", steps=["1. Count the top: 8.", "2. Count the bottom: 8.", "3. Same: True."],
        tools=[EG(4, 2), EG(2, 4)], point="★★★ Different groups can make the same number altogether.",
        tell="“Count each picture. Then compare.”", ell="Frame: “Both have ___ altogether.”", tier2="Build both with 8 cubes: move them into new groups.",
        watch="Saying False because the groups are different. Response: “Count all of each. Same or not?”", reveals="Sees one total made in 2 ways. Skip if overloaded."),
    _gd(intro="In this problem we explain why the groups are not equal.", steps=["1. Count: 5, 5, 4.", "2. One group has 4.", "3. Circle No. Write 4 and 5."],
        tools=[{"k": "counters", "n": 14}], point="★★★ Assessment format: “Explain why”. The reason is the number in each group.",
        tell="“Say why with numbers: one group has ___, not ___.”", ell="Frame: “One group has ___, not ___.”",
        tier2="Count each plate with a finger.", watch="Writing “they look different”. Response: “Use numbers. How many in each?”", reveals="Explains with counts. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we draw and describe 3 equal groups of 2.", steps=["Draw 3 circles.", "2 dots in each.", "3, 2, 6."], tools=[EG(3, 2)],
        point="Make and describe equal groups.", reveals="3 · 2 · 6. Students who draw 2 groups of 3 swap groups and in each.",
        ell="Read aloud.", tier2="Read aloud; allow counters.", watch="Writing 3 equal groups. Note it for tomorrow."),
    _gd(intro="In this problem one group is joined and one is spread out.", steps=["Count each: 3 and 3.", "Equal.", "Write 3."], tools=[EG(2, 3)],
        point="Beat the look distractor.", reveals="Equal, 3. Students who say unequal still judge by the look.",
        ell="Read aloud.", tier2="Read aloud.", watch="Circling Unequal. Note it; recount with cubes tomorrow."),
])


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S_eq(g, e):
    """support card: make g equal groups of e on paper plates, then draw them."""
    return S([f"Put {g} paper plates on the table.", f"Put {e} cubes on each plate, one plate at a time.", f"Count one plate: {e}. Count the plates: {g}.",
              f"Count all the cubes: {g * e}."],
             [f"Draw {g} circles.", f"Draw {e} dots in each circle.", f"Write {g} groups of {e}, {g * e} altogether."],
             f"“Every plate has {e}, so the groups are equal.”", [EG(g, e), {"k": "counters", "n": g * e, "rows": e}])


def S_cnt(counts, why):
    """support card: count each group of a set (equal or not)."""
    return S(["Put cubes on paper plates like the picture: " + ", ".join(str(c) for c in counts) + ".", "Count each plate. Say the number.", why],
             ["Write the number under each group in the picture.", "Ring the numbers that are the same."],
             "“We count each group. The same number in every group means equal.”", [{"k": "counters", "n": sum(counts)}, EG(len(counts), max(counts))])


SUPPORT = {
    "prereq": [
        S(["Put 5 cubes on a plate.", "Move each cube off as you count it.", "Say the last number: 5."], ["Draw 5 dots.", "Cross each dot as you count it."],
          "“The last number we say is how many.”", [{"k": "counters", "n": 5}, {"k": "dotcards", "n": 5}]),
        S(["Make towers of 3 cubes.", "Add 1 tower at a time: 3, 6, 9, 12, 15."], ["Draw a number line 0 to 15.", "Draw jumps of 3.", "Write 12 and 15."],
          "“Each jump is 3 more.”", [{"k": "numbertrack", "from": 0, "to": 15, "hide": [12, 15]}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}]),
        S(["Put 4 cubes on each of 2 plates.", "Line the cubes of each plate up side by side.", "Each cube has a partner: same number."], ["Draw the 2 groups.", "Draw a line from each dot to a dot in the other group."],
          "“Every cube has a partner, so both plates have the same number.”", [EG(2, 4)]),
    ],
    "ido": [S_cnt([3, 3, 2, 3], "One plate has 2: unequal."), S_eq(3, 4)],
    "wedo": [S(["Make 5 groups of 2 cubes: some joined, some apart.", "Count each group: 2.", "Join the apart ones: still 2."], ["Write 2 under each group.", "All the numbers are 2: equal."],
               "“How a group looks does not change how many.”", [EG(5, 2)]),
             S_eq(4, 3), S_cnt([5, 5, 4, 5], "C has 4: not equal to the others."), S_eq(2, 5)],
    "youdo": [S_eq(4, 2), S_eq(3, 5), S_eq(5, 2),
              S(["Build each set with cubes on plates.", "Count each plate in A, then B, then C.", "Keep the sets where every plate matches."], ["Write the number under each plate.", "Tick the sets where all the numbers are the same."],
                "“A set is equal only if every group has the same number.”", [EG(3, 4), EG(4, 2), {"k": "counters", "n": 7}]),
              S_eq(2, 4), S_eq(2, 5),
              S(["Make 4 groups of 2 cubes. Count all: 8.", "Push them together and make 2 groups of 4.", "Count all again: 8."], ["Draw 4 circles of 2 and 2 circles of 4.", "Write the total under each: 8."],
                "“We moved the same 8 cubes. The total did not change.”", [EG(4, 2), EG(2, 4)]),
              S_cnt([5, 5, 4], "One plate has 4, not 5: not equal.")],
    "exit": [S_eq(3, 2),
             S(["Make 3 cubes joined and 3 cubes spread out.", "Count each group: 3 and 3.", "Join the spread ones: still 3."], ["Write 3 under each group.", "Same numbers: equal."],
               "“Joined or spread out, it is still 3.”", [EG(2, 3)])],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Start at 7.", "Count on 3: 8, 9, 10.", "Write 10."],
        point="7 and 3 is a number bond to 10: they fill a ten frame.", ell="Frame: “7 and 3 is ___.”", tier2="Fill a ten frame: 7 red, 3 yellow.",
        watch="Writing 9. Response: “Count on from 7.”", tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}],
        support=S(["Put 7 red counters on a ten frame.", "Add 3 yellow counters.", "The frame is full: 10."], ["Draw a ten frame.", "Draw 7 dots and 3 crosses.", "Write 7 + 3 = 10."],
                  "“7 and 3 fill the frame, so they make 10.”", [{"k": "tenframe", "count": 10}])),
    _gd(intro="In this box we compare 46 and 64.", steps=["Look at the tens: 4 and 6.", "6 tens is more.", "Circle 64."],
        point="We compare the tens first: 64 has 6 tens, 46 has only 4 tens.", ell="Frame: “___ is greater than ___.”", tier2="Build both with rods and cubes.",
        watch="Circling 46 (6 ones). Response: “Look at the tens first.”", tools=[{"k": "compare", "a": 46, "b": 64}],
        support=S(["Build 46 and 64 with rods and cubes.", "Count the rods in each: 4 and 6.", "More rods: 64 is greater."], ["Draw 4 sticks and 6 dots; 6 sticks and 4 dots.", "Compare the sticks."],
                  "“Tens are worth more than ones, so compare the tens first.”", [{"k": "compare", "a": 46, "b": 64}, {"k": "bundles", "tens": 6, "ones": 4}])),
    _gd(intro="In this box we count in 2s.", steps=["Say 2, 4, 6.", "2 more: 8.", "2 more: 10."],
        point="Counting in 2s adds 2 each time.", ell="Frame: “After 6 comes ___.”", tier2="Count pairs of cubes.",
        watch="Writing 7, 8. Response: “Jump 2 each time.”", tools=[{"k": "numbertrack", "from": 0, "to": 10, "hide": [8, 10]}],
        support=S(["Make 5 pairs of cubes.", "Count each pair: 2, 4, 6, 8, 10."], ["Draw a number line 0 to 10.", "Draw jumps of 2.", "Write 8 and 10."],
                  "“Each jump is 2 more.”", [{"k": "counters", "n": 10, "rows": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}])),
    _gd(intro="In this box we count the sides of a pentagon.", steps=["Put a finger on one side.", "Count each side once.", "Write 5."],
        point="A side is a straight line on the shape. This shape has 5 sides.", ell="Frame: “It has ___ sides.”", tier2="Mark the first side with a dot.",
        watch="Counting a side twice. Response: “Start at the dot.”", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}],
        support=S(["Make the shape with 5 sticks.", "Touch each stick and count.", "5 sticks: 5 sides."], ["Draw the shape.", "Number each side 1 to 5."],
                  "“Each straight line is 1 side.”", [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Equal groups are the start of multiplication (2.OA.C.4, 3.OA.A.1); not in the Grade 1 CCSS."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[46, 64], answer=64, correct_when='Points to or taps 64: 64', tool={'k': 'compare', 'a': 46, 'b': 64}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 8 and 10 (or holds up the cards): 8, 10', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [8, 10]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'counters', 'n': 5}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 12 and 15 (or holds up the cards): 12, 15', tool={'k': 'numbertrack', 'from': 0, 'to': 15, 'hide': [12, 15]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no.', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (4 and 4)', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['equal', 'unequal'], answer='unequal', correct_when='Points to or taps unequal: Unequal. One group has 2.', tool={'k': 'counters', 'n': 11}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ equal groups of ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 equal groups of ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ altogether.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 3, 4 and 12 (or holds up the cards): 3 equal groups · 4 in each group · 12 altogether', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['equal', 'unequal'], answer='equal', correct_when='Points to or taps equal: Equal. There are 2 in each group.', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': 10}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ groups of ___', correct_when='Says 3, 4 and 3 (or holds up the cards): Draw 3 in the empty plate · 4 groups with 3 in each group', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='point', prompt='Point to the letter.', at=3, correct_when='Points to C (4, the others have 5)', tool={'k': 'counters', 'n': 19}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. There are 2 equal groups of 5.', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ equal groups of ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 equal groups of ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 4 and 2 (or holds up the cards): 4 equal groups · 2 in each group', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ equal groups of ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 equal groups of ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___ altogether.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 3, 5 and 15 (or holds up the cards): 3 · 5 · 15 altogether', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ groups of ___', correct_when='Says 2, 5 and 2 (or holds up the cards): Draw 2 · 5 groups with 2 in each group', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': 10}),
        dict(mode='point', prompt='Point to all the sets of equal groups.', correct_when='Points to A and C', tool={'k': 'counters', 'n': 12}),
        dict(mode='point', prompt='Point to the picture.', at=1, correct_when='Points to A', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='build', prompt='Use counters in equal groups to show 2 equal groups of 5.', correct_when='Builds it: 2 circles with 5 in each · 10 altogether', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Both have 8 altogether.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. One group has 4. The others have 5.', tool={'k': 'counters', 'n': 14}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ equal groups of ___, ___ altogether', correct_when='Says 3, 2, 3, 2 and 6 (or holds up the cards): 3 circles with 2 in each · 3 · 2 · 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['equal', 'unequal'], answer='equal', correct_when='Points to or taps equal: Equal. There are 3 in each group.', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6}),
    ],
})
