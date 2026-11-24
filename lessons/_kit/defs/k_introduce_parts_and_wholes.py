"""Kindergarten · Introduce parts and wholes.
Sources: WRM Y1 Autumn Block 2 Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: things sorted into 2 hoops, cube rows split
into 2 parts, story bands. No part-whole diagram and no + or = yet (that is Step 2 and Step 3)."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_w13 import who_has, pics_row
from defs._k_w11 import crow
from defs._yb09 import add_intros, add_tools
from defs._yb01 import w4, wcount, wshape, wcmp, wtens
from defs._k_w10 import hoops, hoop_throw, kids, big_circles, draw_box, tower, many, pps, pps1, there_are, RED, YEL, GRN, BLU, BRN, ORG

# compact stem frames (fit a half-width Kindergarten cell): the full stem is said aloud
PF = "<!--PF-->"          # marker: the stem boxes are drawn under the picture (pwb below)
_FN = 'font-family="Andika, sans-serif"'
BW, BH = 105, 70         # landscape write-in box (1.5 x as wide as tall)


def _bx(x, y, bw=None):
    return f'<rect x="{x}" y="{y}" width="{bw or BW}" height="{BH}" rx="6" fill="white" stroke="#222" stroke-width="3"/>'


def _txt(x, y, t, a="middle"):
    return f'<text x="{x}" y="{y}" {_FN} font-size="46" text-anchor="{a}">{t}</text>'


def band(whole=True, bw=None):
    """the stem as write-in boxes: '[ ] and [ ]' (the 2 parts), then 'whole [ ]'. Narrow enough for a half cell."""
    W = 2 * (bw or BW) + 100 + 8
    b = _bx(4, 4, bw) + _txt(4 + (bw or BW) + 50, 4 + BH / 2 + 14, "and") + _bx(4 + (bw or BW) + 100, 4, bw)
    h = BH + 8
    if whole:
        b += _txt(4 + BW + 40 + 2, h + 22 + BH / 2 + 14, "whole", "end") + _bx(4 + BW + 50, h + 22)
        h += BH + 22
    return svg._svg(W, h + 2, b).replace('<svg ', '<svg data-band="1" ', 1)


def _wh(pic):
    import re
    vb = re.search(r'viewBox="([^"]+)"', pic).group(1).split()
    return float(vb[2]), float(vb[3])


def _inner(pic):
    import re
    return re.sub(r'^<svg[^>]*>|</svg>$', '', pic.strip())


def flat(*pics, gap=22, maxw=330, minw=300, maxh=120):
    """pictures one under another in ONE svg (groups, no nested svg: the sheet sizes one picture), each centered and
    scaled down to at most maxw units wide."""
    items = []
    for pc in pics:
        w, h = _wh(pc); k = min(1, maxw / w, (maxh / h) if 'data-band' not in pc else 1)
        items.append((pc, w * k, h * k, k))
    W = max(minw, max(w for _, w, _, _ in items))
    y, body = 0, ""
    for pc, w, h, k in items:
        body += f'<g transform="translate({(W - w) / 2:.1f},{y:.1f}) scale({k:.4f})">{_inner(pc)}</g>'
        y += h + gap
    return svg._svg(round(W), round(y - gap), body).replace('<svg ', '<svg data-write="1" ', 1)


def pwb(pic, whole=True):
    """picture on top, the stem boxes ('[ ] and [ ]', 'whole [ ]') below it."""
    return flat(pic, band(whole))


W4, WARM = w4([
    wcount(8),
    wshape("triangle", ("circle", "tri", "square"), "the triangle (2nd shape)"),
    wcmp("greater", [14, 19], 19),
    wtens(7),
])

L = dict(
    id="K_Introduce_parts_and_wholes", warm_h=30, check_h=48,
    tools=["counters", "cube", "tenframe", "dots"],
    grade="Kindergarten",
    title="Introduce parts and wholes",
    ican="I can find the parts and the whole.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 1",
    warm_domains=["Counting", "Shape", "Compare", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'How many counters?<div class="vis">{crow(7)}</div><p class="big">{SBOX}</p>', a="7", slide="How many counters are there?"),
        dict(q=f'How many are <b>red</b>?<div class="vis">{crow(4, 2)}</div><p class="big">{SBOX}</p>', a="4", slide="How many counters are red?"),
        dict(q=f'5 is made of 2 and<div class="vis">{crow(2, 3, split=True)}</div><p class="big">{SBOX}</p>', a="3", slide="5 is made of 2 and ___"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "some of it"), ("altogether", "all of them together")],
        svg=svg.side_by_side(tower(3, 1, s=60), hoops(many("cube", 3, RED), many("cube", 1, YEL), labels=("part", "part"), s=54), gap=50),
        rule="4 cubes is the whole. Break it: 3 is a part, 1 is a part. The whole is all of it. A part is some of it. The 2 parts join to make the whole.",
        stem="___ is a part. ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(prompt="Swap the parts. Is the whole the same?", svg=svg.stack(tower(2, 3, s=50, gap=40, c2=GRN), tower(3, 2, s=50, gap=40, c1=GRN, c2=RED), gap=24),
             work=PF + yes_no(), a="2 and 3, or 3 and 2: the whole is 5. Yes, the same.",
             notes="DO: Show 2 red and 3 green. SAY: '2 is a part. 3 is a part. The whole is 5.' Swap them round. ASK: 'Is the whole the same?' Count again: 5. 'It does not matter which part we say first.'"),
        dict(prompt="Shake and drop 8 counters.", svg=crow(5, 3, split=True, r=24, gap=56),
             work=PF, a="5 is a part. 3 is a part. The whole is 8.",
             notes="DO: Shake 8 two-color counters in a cup and drop them. Sort red and yellow. SAY: '5 red: 5 is a part. 3 yellow: 3 is a part. 8 altogether: the whole is 8.' ASK: 'Is the whole bigger than each part?'"),
    ],
    wedo=[
        dict(prompt="Throw 7 bean bags. How many in the hoop?", svg=hoop_throw(3, 4),
             work=PF, a="3 is a part. 4 is a part. The whole is 7.",
             notes="Act it out: a real hoop and 5 bean bags. ASK: 'How many in? How many out? How many altogether?' Partners say the stem."),
        dict(prompt="The children sort the fruit.", svg=hoops(many("apple", 5), many("pear", 2), labels=("apples", "pears")),
             work=PF, a="5 is a part. 2 is a part. The whole is 7.",
             notes="ASK: 'Which part is the apples? Which part is the pears? How many fruit altogether?' Then sort a different way (red and green) and ask: 'Is the whole still 7?'"),
        dict(prompt="Sort: fruit and not fruit.", svg=hoops(many("apple", 4) + many("pear", 4), [], labels=("fruit", "not fruit")),
             work=PF, a="8 is a part. 0 is a part. The whole is 8.",
             notes="ASK: 'How many are fruit? How many are not fruit?' Point to the empty hoop: 'Nothing. Zero. Zero is a part too.' SAY: '8 is a part. 0 is a part. The whole is 8.'"),
        dict(prompt="Do you have a pet?", svg=hoops(many("child", 1, BLU), many("child", 4, RED), labels=("Yes", "No"), s=46),
             work=PF, a="1 is a part. 4 is a part. The whole is 5.",
             notes="Ask 5 students: 'Do you have a pet?' They stand in the Yes or No hoop. ASK: 'How many in Yes? In No? How many children altogether?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the parts and the whole.", svg=hoops(many("counter", 6, RED), many("counter", 1, YEL)),
             work=PF, a="6 is a part. 1 is a part. The whole is 7."),
        dict(stars=1, prompt="2 dogs and 1 cat. Find the parts and the whole.", svg=hoops(many("dog", 2), many("cat", 1), labels=("dogs", "cats")),
             work=PF, a="2 is a part. 1 is a part. The whole is 3."),
        dict(stars=1, prompt="Frogs: some on the log, some in the pond.", svg=who_has([("log", many("frog", 2)), ("pond", many("frog", 6))], per=6),
             work=PF, a="2 is a part. 6 is a part. The whole is 8."),
        dict(stars=2, prompt="Draw 5 counters. Put them into 2 groups.", svg=big_circles(2, r=78),
             work=PF, a="Any 2 groups that make 5, e.g. 2 is a part, 3 is a part, the whole is 5."),
        dict(stars=2, prompt="6 counters. 2 different ways.", svg=svg.stack(crow(1, 5, split=True), crow(3, 3, split=True), gap=20),
             work=PF + PF, a="1 and 5, the whole is 6. 3 and 3, the whole is 6."),
        dict(stars=3, prompt="Tiny says: the whole is 7. Is Tiny right?", svg=crow(7, 2, split=True),
             work=yes_no() + f'<p class="frame">Whole: {SBOX}</p>', a="No. 7 is a part. 2 is a part. The whole is 9."),
        dict(stars=3, prompt="All 6 balls went in the hoop!", svg=hoop_throw(6, 0, kind="ball", col=ORG),
             work=PF, a="6 is a part. 0 is a part. The whole is 6."),
    ],
    exit=[
        dict(wide=True, prompt="Birds in the sky and in the tree. Find the parts and the whole.", svg=who_has([("sky", many("bird", 2, BLU)), ("tree", many("bird", 4, BLU))]),
             work=PF, a="2 in the sky, 4 in the tree. 2 is a part. 4 is a part. The whole is 6."),
        dict(wide=True, prompt="7 apples. 0 pears. Can 0 be a part?", svg=hoops(many("apple", 7), [], labels=("apples", "pears"), per=4),
             work=yes_no() + PF, a="Yes. 7 is a part. 0 is a part. The whole is 7."),
    ],
)
for _k in ("ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        n = _p.get("work", "").count(PF)
        if n == 1:
            _p["svg"] = pwb(_p["svg"]); _p["work"] = _p["work"].replace(PF, "")
        elif n == 2:          # 6 counters, 2 ways: each row of counters with its own '[ ] and [ ]'
            _p["svg"] = flat(crow(1, 5, split=True), band(False), crow(3, 3, split=True), band(False, bw=86), gap=16)
            _p["work"] = ""

# ---------- Guide D (Y1 Aut B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 1 · Introduce parts and wholes"
L["guide_url"] = "https://drive.google.com/file/d/16trV_ub293VLfiZ_2SNe4jboaFPqavM2/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A whole can be split into 2 parts, and the parts join back to make the whole: “___ is a part. ___ is a part. The whole is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the whole is all of it; a part is some of it. Swapping the parts does not change the whole. Zero can be a part.</div>
<h4>Key model</h4><p>Real objects, counters or cubes split into 2 groups (2 hoops).</p>
<h4>Avoid</h4><p>The part-whole model diagram (Step 2) and any + or = sentence (Step 3).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (last term), compare to 20 (last month), tens to 100 (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a group to 10 reliably.</li><li>Count one color in a group.</li><li>Composition: 5 is made of 2 and 3.</li></ul>
<div class="dnm"><b>Gate:</b> if counting a small set is not reliable, stay here. Run the TA pre-teach first: 7 sheep into 2 fields, say the stem.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = some of it</li><li><b>altogether</b> = all of them together</li></ul>
<h4>Teacher words</h4><ul><li>“Where is the whole? Where are the parts?”</li><li>“How many in this part? How many altogether?”</li><li>“If I swap the parts, is the whole the same?”</li><li>“Can zero be a part? Show me.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show the whole and count it.</li><li>Split it into 2 groups: the parts.</li><li>Count each part.</li><li>Say “___ is a part. ___ is a part. The whole is ___.”</li><li>Swap the parts: is the whole the same?</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes up part and whole:</b> “The whole holds both parts. Count them all.”</li><li><b>Thinks swapping changes the whole:</b> count again, same whole.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a part, partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Says 0 cannot be a part:</b> “8 in this hoop, 0 in that hoop. The whole is still 8.”</li><li><b>Miscounts a group:</b> “Point to each one and count.”</li></ul>
<h4>If stuck</h4><p>Stand 2 students in one hoop and 3 in another, then join them. Say the stem together.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters, cubes and 2 hoops (or 2 paper plates) on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: name the whole, split into 2 parts, say the stem. Leave the ★★★ problems (Tiny, zero) until the first split is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Birds: 2 in the sky, 4 in the tree, the whole is 6. Shows: reads parts and whole, says the stem.</li><li>7 apples, 0 pears: yes, 0 can be a part. Shows: reasons about zero as a part.</li></ul>
<h4>Show call</h4><p>Split 9 counters into 2 groups (4 and 5): “Which are the parts? What is the whole? Now swap them. Same whole?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is a part. ___ is a part. The whole is ___.”</p><h4>Support</h4><p>Counters, cubes and 2 paper hoops on the tables. Students can put real counters on the hoops before they write.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is greater.”",
    tier2="Read every box aloud. Touch each counter once; trace each shape with a finger; find both numbers on a number track; count the rods in 10s: 10, 20, 30.")
for p, g in zip(L["prereq"], [
    _gd(point="Count a group to 10 one by one.", say="“Touch and count. How many counters?”", ell="Frame: “There are ___ counters.” Choral, then partner.",
        tier2="Give 7 real counters; slide each one across as you count.", watch="Counting one counter twice. Response: “Touch each one once. Push it away when you count it.”"),
    _gd(point="Count only one color in a group.", say="“How many are red?”", ell="Point to red, say “red”, students repeat. Frame: “___ are red.”",
        tier2="Cover the yellow counters with a card.", watch="Saying 6 (counting all). Response: “Only the red ones. Touch the red.”"),
    _gd(point="A number is made of 2 smaller numbers.", say="“5 is made of 2 and what?”", ell="Gesture: two hands apart for the 2 groups. Frame: “5 is made of 2 and ___.”",
        tier2="Break a tower of 5 cubes into 2 and 3, then join it back.", watch="Writing 5 or 7. Response: “2 are here. How many are in the other group?”",
        stuck="Gate: if counting a small set is not reliable, run the TA pre-teach (7 sheep into 2 fields) before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, part, altogether.", point="The whole is all of it. A part is some of it. The parts join to make the whole.",
                       ell="Pre-teach 3 words only: whole, part, altogether. Gesture: one big circle with your arms for “whole”, one hand for “part”.",
                       student="“___ is a part. ___ is a part. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: split real cubes into 2 hoops before saying any numbers. Keep the hoops on the desk.")
for p, g in zip(L["ido"], [
    _gd(point="Swapping the parts does not change the whole.", say="“If I swap the parts, is the whole the same?”", student="“2 and 3, or 3 and 2. The whole is 5.”",
        ell="Teach “swap”: cross your arms. Frame: “The whole is the same.”", tier2="Students swap 2 real cube sticks and count again.",
        watch="Thinking 3 and 2 makes a different whole. Response: “Count again. Is it still 5?”"),
    _gd(point="A random split still has 2 parts and 1 whole.", say="“How many red? How many yellow? How many altogether?”", student="“5 is a part. 3 is a part. The whole is 8.”",
        ell="Teach “shake” and “drop” with the action. Frame: “___ are red. ___ are yellow.”", tier2="Sort the dropped counters into 2 lines before counting.",
        watch="Saying a part is bigger than the whole. Response: “The whole holds both parts. It is the biggest.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Parts from a real action: in the hoop and out of the hoop.", say="“How many in? How many out? How many altogether?”", ell="Teach “in” and “out” with a real hoop. Frame: “___ are in. ___ are out.”",
        tier2="Act it out with real bean bags.", watch="Counting only the bags in the hoop as the whole. Response: “The whole is all the bags: in and out.”"),
    _gd(point="Sort into 2 groups: each group is a part.", say="“Which part is the apples? How many fruit altogether?”", ell="Point and name: apple, pear. Students repeat.",
        tier2="Give real or paper fruit to sort into 2 plates.", watch="Miscounting the apples. Response: “Point to each one and count.”",
        stuck="Count the apples, cover them, then count the pears."),
    _gd(point="Zero can be a part.", say="“How many are not fruit? Is that a part?”", student="“8 is a part. 0 is a part. The whole is 8.”",
        ell="Show an empty hand: “zero, none, nothing.” Students repeat “zero”.", tier2="Forced choice: “Is the hoop empty? Yes or no?” Then “How many? 0.”",
        watch="Saying 0 cannot be a part. Response: “This hoop has 0. 8 and 0 make the whole of 8.”"),
    _gd(point="A question splits a group into 2 parts.", say="“How many said yes? How many said no? How many children altogether?”", ell="Teach “yes” and “no” with thumbs. Frame: “___ said yes.”",
        tier2="Real children stand in 2 real hoops.", watch="Counting a child twice. Response: “Each child is in one hoop only.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read 2 parts and the whole from 2 hoops.", steps="1. Count the red: 6. 2. Count the yellow: 1. 3. Count them all: 7. 4. Say and write the stem.",
        tell="“Each hoop is a part. All of them is the whole.”", ell="Frame: “6 is a part. 1 is a part. The whole is 7.” Say it to a partner first.",
        tier2="Put real counters on the hoops, then count.", watch="Writing 6 as the whole. Response: “Count all of them. That is the whole.”"),
    _gd(point="Parts with pictures: dogs and cats.", steps="1. Count the dogs. 2. Count the cats. 3. Count all the animals. 4. Write the stem.",
        tell="“The dogs are a part. The cats are a part. All the animals are the whole.”", ell="Point and name: dog, cat, animals. Students repeat.",
        tier2="Tick each animal as you count it.", watch="Miscounting a group. Response: “Touch each one and count.”"),
    _gd(point="Parts by place: on the log and in the pond.", steps="1. Count the frogs on the log. 2. Count the frogs in the pond. 3. Count all the frogs. 4. Write the stem.",
        tell="“Count each band. Then count all the frogs.”", ell="Teach “log” and “pond” with the picture. Frame: “___ frogs are on the log.”",
        tier2="Cover one band with a card while counting the other.", watch="Writing 6 for the whole. Response: “The whole is every frog, in both places.”"),
    _gd(point="★★ Make your own 2 parts of 5.", steps="1. Draw 5 counters, some in each circle. 2. Count each circle. 3. Check: are there 5 altogether? 4. Write the stem.",
        tell="“Draw 5 dots in all. Count them all before you write.”", ell="Frame: “___ is a part. ___ is a part. The whole is 5.”",
        tier2="Place 5 real counters into the 2 circles first, then draw them.", watch="Drawing 5 in each circle. Response: “5 altogether. Count all your dots.”",
        reveals="Can make a whole into 2 parts."),
    _gd(point="★★ The same whole splits different ways.", steps="1. Count the red in row 1, then the yellow. 2. Write the stem. 3. Do the same for row 2. 4. Is the whole the same?",
        tell="“Both rows have 6. The parts are different.”", ell="Frame: “1 is a part. 5 is a part. The whole is 6.” Partners take a row each.",
        tier2="Build each row with real counters.", watch="Thinking the wholes are different. Response: “Count both rows. Are they both 6?”"),
    _gd(point="★★★ The whole is bigger than each part.", steps="1. Count the red: 7. 2. Count the yellow: 2. 3. Count all: 9. 4. Tiny is wrong: 7 is only a part.",
        tell="“The whole is all of them. Is 7 all of them?”", ell="Thumbs up for right, thumbs down for wrong. Frame: “Tiny is wrong. The whole is ___.”",
        tier2="Count all the counters with a finger, then the red only.", watch="Agreeing with Tiny. Response: “Did you count the yellow too?”",
        reveals="Knows the whole includes both parts. Skip if overloaded."),
    _gd(point="★★★ Zero as a part.", steps="1. Count the balls in the hoop: 6. 2. Count the balls out: 0. 3. The whole is 6. 4. Write the stem.",
        tell="“No balls outside means 0. 0 is a part.”", ell="Frame: “0 balls are out.” Show an empty hand for zero.",
        tier2="Act it out: put all 6 balls in a real hoop.", watch="Leaving the second part blank. Response: “How many are out? 0. Write 0.”",
        reveals="Sees zero as a part. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Read parts and whole from a story picture.", reveals="Reads parts (2, 4) and the whole (6) and says the stem.",
        ell="Read the sentences aloud. Point to sky and tree.", tier2="Read aloud; allow counters.",
        watch="Writing 4 or 2 as the whole. Note it; do not correct during the exit ticket."),
    _gd(point="Zero can be a part.", reveals="Reasons that 7 and 0 make 7.", ell="Read the question aloud. Teach “zero” with an empty hand before they start.",
        tier2="Read aloud; let them point to the empty hoop.", watch="Circling No because the hoop is empty. Note it for tomorrow's model lesson."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb29): spaced warm-up, student lines, tools, the WHY in the notes ----------
L["student_intro"] = "In this lesson we will find the parts and the whole. The 2 parts join to make the whole."
CT = lambda n: {"k": "counters", "n": n}
PWT = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
add_tools(L, "prereq", [[CT(7)], [CT(6)], [CT(5), {"k": "cube"}]])
add_tools(L, "ido", [[{"k": "cube"}, PWT(5, 2, 3)], [CT(8), PWT(8, 5, 3)]])
add_tools(L, "wedo", [[CT(7)], [CT(7)], [CT(8)], [CT(5)]])
add_tools(L, "youdo", [[CT(7)], [CT(3)], [CT(8)], [CT(5)], [CT(6)], [CT(9)], [CT(6)]])
add_tools(L, "exit", [[CT(6)], [CT(7)]])
add_intros(L,
    prereq=["In this problem we count the counters.", "In this problem we count only the red counters.", "In this problem we find what 5 is made of."],
    ido=["In this problem we swap the 2 parts. Is the whole the same?", "In this problem we shake and drop 8 counters."],
    wedo=["In this problem we throw 7 bean bags at a hoop.", "In this problem we sort fruit into 2 hoops.",
          "In this problem we sort: fruit and not fruit.", "In this problem we ask: do you have a pet?"],
    youdo=["In this problem we find the parts and the whole.", "In this problem we find the dogs, the cats and all the animals.",
           "In this problem we count frogs on the log and in the pond.", "In this problem we draw 5 counters in 2 groups.",
           "In this problem we split 6 counters 2 ways.",
           "In this problem we check Tiny. Tiny says the whole is 7.", "In this problem all 6 balls go in the hoop."],
    exit=["In this problem we find the birds in the sky and in the tree.", "In this problem we check: can 0 be a part?"])
# the WHY in the teaching points (concept, not only steps)
import re as _re
def _pt(p, txt):
    p["guide"] = _re.sub(r'<h4>Teaching point</h4><p>.*?</p>', lambda m: f'<h4>Teaching point</h4><p>{txt}</p>', p["guide"], count=1)
_pt(L["ido"][0], "Swapping the parts does not change the whole: no cube is added or taken away, so the count is still 5.")
_pt(L["ido"][1], "A random split still has 2 parts and 1 whole. The whole is the biggest because it holds both parts.")
_pt(L["wedo"][2], "Zero can be a part: an empty hoop is a part with nothing in it, so the whole is all in the other part.")
_pt(L["youdo"][6], "★★★ The whole is bigger than each part, because the whole holds both parts: 7 red and 2 yellow is 9.")
