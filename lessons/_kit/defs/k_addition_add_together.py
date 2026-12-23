"""Kindergarten · Addition - add together.
Sources: WRM Y1 Autumn Block 2 Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two-color ten frames, picture ten frames,
cube towers and part-whole models, big and uncluttered for SPED/ELL Kindergarten students.
Upgraded 24 Nov (yb06): 4-box spaced warm-up, student intro, intro / steps / tools on every note, 4-page
Kindergarten sheet (ten frames drawn so the sheet keeps them in half-width cells)."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils  # noqa: F401
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._k_addition import (tf2, pw, square, icon_frame, tower, triangle_big, add_sent, parts_stem, TF,  # noqa: F401
                              RED, YEL, GRN, BLU, BRN)
from defs._k_w09 import trk, vrods
from defs.k_addition_add_more import soft, tfs

WB = "#f4f1ea"   # white bear


def two(k1, n1, k2, n2, c1=None, c2=None, cell=46):
    """a picture ten frame: n1 of one kind, then n2 of another (or another color)."""
    return soft(icon_frame([(k1, c1)] * n1 + [(k2, c2)] * n2, cell=cell, write=True))


def PW(whole, parts):
    """partwhole tool cfg ("?" = the unknown)."""
    return {"k": "partwhole", "whole": whole, "parts": parts}


def TFT(a, b=0):
    """tenframe tool cfg: a + b counters on one frame."""
    return {"k": "tenframe", "count": a + b}


def frame_pw(a, b, cell=40, r=34, fs=32, stack=False):
    """a two-color ten frame (a red, b yellow) and, beside it, a part-whole model with the whole left empty.
    stack=True (picture fixes, 4 Dec): the part-whole model under the ten frame, so a half-width sheet box draws both big."""
    import re
    f = tfs(a, b, cell=cell); p = pw(None, [a, b], r=r, fs=fs)
    def inner(x):
        w = float(re.search(r'width="([\d.]+)"', x).group(1)); h = float(re.search(r'height="([\d.]+)"', x).group(1))
        return w, h, re.sub(r'^<svg[^>]*>|</svg>$', '', x)
    fw, fh, fb = inner(f); pw_, ph, pb = inner(p)
    if stack:
        Wd, gap = max(fw, pw_), 24
        body = f'<g transform="translate({(Wd-fw)/2},0)">{fb}</g><g transform="translate({(Wd-pw_)/2},{fh+gap})">{pb}</g>'
        return soft(svg._svg(Wd, fh + gap + ph, body).replace('<svg ', '<svg data-write="1" ', 1))
    H, gap = max(fh, ph), 28
    body = f'<g transform="translate(0,{(H-fh)/2})">{fb}</g><g transform="translate({fw+gap},{(H-ph)/2})">{pb}</g>'
    return soft(svg._svg(fw + gap + pw_, H, body).replace('<svg ', '<svg data-write="1" ', 1))


L = dict(
    id="K_Addition_add_together", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "partwhole", "cube"],
    grade="Kindergarten",
    title="Addition - add together",
    ican="I can put 2 parts together to find the whole.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 8",
    warm_domains=["Counting", "Length", "Compare", "Tens and ones"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">4, 5, 6, {SBOX}</p>', a="7", slide="4, 5, 6, ___"),
             high=dict(q=f'Fill the gap.<p class="big">7, {SBOX}, 9, 10</p>', a="8", slide="7, ___, 9, 10")),
        dict(low=dict(q=f'Circle the number <b>three</b>.{choices([8, 3, 5])}', a="3", slide="Which number is three: 8, 3 or 5?"),
             high=dict(q=f'Circle the number <b>nineteen</b>.{choices([19, 90, 9])}', a="19", slide="Which number is nineteen: 19, 90 or 9?")),
        dict(low=dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("tri", "circle", "rect")}</div>', a="the triangle (1st shape)", slide="Circle the triangle."),
             high=dict(q=f'Circle the shape that is <b>not</b> a square.<div class="vis">{wshapes("square", "square_s", "rect")}</div>', a="the long rectangle (3rd shape)", slide="Circle the shape that is not a square.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> tower.<div class="vis">{wtowers(5, 2)}</div>', a="the 2nd tower", slide="Circle the shorter tower."),
             high=dict(q=f'Circle the <b>tallest</b> tower.<div class="vis">{wtowers(4, 3, 5)}</div>', a="the 3rd tower", slide="Circle the tallest tower.")),
    ],
    prereq=[
        dict(q=f'How many?<div class="vis">{tfs(5)}</div><p class="big">{SBOX}</p>', a="5", slide="A full row. How many?"),
        dict(q=f'How many?<div class="vis">{tfs(9)}</div><p class="big">{SBOX}</p>', a="9", slide="One space is empty. How many?"),
        dict(q=f'Find the part.<div class="vis">{pw(7, [5, None], r=34, fs=32)}</div>', a="2", slide="The whole is 7. One part is 5. What is the other part?"),
    ],
    intro=dict(
        vocab=[("part", "one group"), ("whole", "all of it together"), ("in all", "how many in all")],
        svg=svg.side_by_side(tf2(5, 2, cell=72), pw(7, [5, 2]), gap=40),
        rule="Count each part. Put the 2 parts together. That is the whole.",
        stem="One part is ___. The other part is ___. The whole is ___.",
    ),
    ido=[
        dict(prompt="Make a tower with 2 colors.", svg=tower(5, 2, s=40),
             work=add_sent(), a="One part is 5. The other part is 2. The whole is 7. 5 + 2 = 7",
             notes="DO: Build a tower: 5 red cubes, 2 green cubes. Touch and count the red: 5. Touch and count the green: 2. Count the whole tower: 7. SAY: 'One part is 5. The other part is 2. The whole is 7. 5 plus 2 is equal to 7.' Write 5 + 2 = 7. Say 'is equal to', not 'makes'."),
        dict(prompt="How many animals in all?", svg=two("dog", 5, "cat", 1),
             work=add_sent(),
             a="5 dogs, 1 cat. 6 animals in all. 5 + 1 = 6",
             notes="DO: Point to the dogs: 'One part is 5.' Point to the cat: 'The other part is 1.' Sweep your hand around both: 'In all there are 6. The whole is 6.' Write 5 + 1 = 6. The top row is full, so we know 5 with no counting."),
    ],
    wedo=[
        dict(prompt="How many candies in all?", svg=two("sweet", 2, "sweet", 4, "#e85d9a", GRN),
             work=add_sent(), a="One part is 2. The other part is 4. The whole is 6. 2 + 4 = 6",
             notes="ASK: 'How many pink? How many green? How many in all?' Partners say the stem: 'One part is 2. The other part is 4. The whole is 6.' Then write 2 + 4 = 6."),
        dict(prompt="3 red cars. 6 yellow cars. How many cars in all?", svg=two("car", 3, "car", 6, RED, YEL),
             work=add_sent(), a="9 cars. 3 + 6 = 9",
             notes="ASK: 'How many spaces are empty?' One space. 'A full frame is 10, so one space means 9.' Write 3 + 6 = 9. Count once to check, then trust it."),
        dict(prompt="6 yellow candies. 1 green candy. Draw counters.", svg=tfs(0, write=True),
             work=add_sent(), a="7 candies. 6 + 1 = 7",
             notes="DO: Draw 6 yellow counters first, then 1 green. Use real two-color counters on the frame first if needed. ASK: 'How many candies in all?' 6 + 1 = 7."),
        dict(prompt="Lulwa says the whole is 10. Find the whole.", svg=pw(None, [2, 3], r=30, fs=30),
             work=f'<p class="frame">2 + 3 = {BOX}</p>', a="5. Lulwa is wrong. The parts are 2 and 3. The whole is 5. 2 + 3 = 5",
             notes="ASK: 'Which are the parts? Which is the whole?' Lulwa counted 2, 3 AND 5. SAY: 'The whole is made from the parts. Do not count it twice.' 2 + 3 = 5."),
    ],
    youdo=[
        dict(stars=1, prompt="How many bears in all?", svg=two("bear", 4, "bear", 3, WB, BRN),
             work=add_sent(),
             a="4 white, 3 brown. 7 bears in all. 4 + 3 = 7"),
        dict(stars=1, prompt="How many balls in all?", svg=two("ball", 5, "ball", 5, YEL, BLU),
             work=add_sent(), a="10 balls. 5 + 5 = 10"),
        dict(stars=1, prompt="Find the whole. Write it in the top circle.", svg=frame_pw(6, 2, cell=50, r=44, fs=40, stack=True),
             work=f'<p class="frame">6 + 2 = {BOX}</p>', a="8. 6 + 2 = 8"),
        dict(stars=2, prompt="1 blue car. 8 red cars. Draw counters.", svg=tfs(0, write=True),
             work=add_sent(), a="9 cars. 1 + 8 = 9"),
        dict(stars=2, prompt="Tariq has 3 apples and 7 pears. Draw counters.", svg=tfs(0, write=True),
             work=add_sent(), a="10 pieces of fruit. 3 + 7 = 10"),
        dict(stars=2, prompt="Rashid has 1 dog and 4 cats. How many pets?", svg=pw(None, [1, 4], r=30, fs=30),
             work=add_sent(), a="5 pets. 1 + 4 = 5"),
        dict(stars=3, prompt="Ahmed says 2 + 7 = 8. Is Ahmed right?", svg=tfs(2, 7, write=True),
             work=yes_no() + add_sent(2, 7), a="No. 2 + 7 = 9"),
        dict(stars=3, prompt="Color 2 parts. Make a whole of 6.", svg=tfs(0, write=True),
             work=add_sent(None, None, 6), a="Any 2 parts, e.g. 2 + 4 = 6, 1 + 5 = 6, 3 + 3 = 6"),
    ],
    exit=[
        dict(prompt="5 red. 3 yellow. Find the whole.", svg=tfs(5, 3),
             work=f'<p class="frame">5 + 3 = {BOX}</p>', a="8. 5 + 3 = 8"),
        dict(prompt="The parts are 4 and 5. Write the whole in the top circle.", svg=pw(None, [4, 5], r=34, fs=32),
             a="9 in the top circle. 4 + 5 = 9"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 8 · Addition - add together"
L["guide_url"] = "https://drive.google.com/file/d/1a__l89rRhem0KKasU1qE_GI4gNEJXWAx/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Addition brings 2 parts together to make the whole: “One part is ___. The other part is ___. The whole is ___. ___ plus ___ is equal to ___.”</p>
<div class="dnm"><b>Do not miss:</b> read “=” as “is equal to”, never “makes”. Count the parts, not the whole as well. Full row = 5, one space = 9.</div>
<h4>Key model</h4><p>Ten frame with two-color counters (one color per part), then the part-whole model.</p>
<h4>Avoid</h4><p>Saying “makes”. “Adding more” to one group is the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting, length, compare, tens and ones.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a ten frame: a full row is 5.</li><li>One space empty is 9: count once, then trust it.</li><li>Number bonds within 10: whole 7, part 5, the other part is 2.</li></ul>
<div class="dnm"><b>Gate:</b> if number bonds within 10 are not secure, stay there. Run the instructional assistant pre-teach first: fill a ten frame with 4 yellow and 6 red, find bonds to 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = one group</li><li><b>whole</b> = all of it together</li><li><b>in all</b> = how many in all</li></ul>
<h4>Teacher words</h4><ul><li>“What are the parts? What is the whole?”</li><li>“How many are there in all?”</li><li>“What is the addition sentence?”</li><li>“Read it: 5 plus 2 is equal to 7.”</li></ul>
<h4>Routine</h4><p>See it, touch each part, say the stem, write the sentence. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the 2 parts: count each color.</li><li>Bring them together: find the whole.</li><li>Say “One part is ___, the other part is ___, the whole is ___.”</li><li>Write ___ + ___ = ___ and read “is equal to”.</li><li>Show it on the ten frame: spot a full row or one space.</li></ol>
<h4>Watch for</h4><ul><li><b>Reads = as “makes”:</b> “= means is equal to. Both sides are the same.”</li><li><b>Counts all every time:</b> “A full row is 5. No need to count.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to one part, then the other. Partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts the parts and the whole (2 + 3 + 5 = 10):</b> “The whole is made from the parts. Do not count it twice.”</li><li><b>Swaps a part and the whole:</b> “Which is biggest? The whole is the total of the parts.”</li></ul>
<h4>If stuck</h4><p>Use 2 + 3 on the ten frame first, then come back to the bigger numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames and two-color counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: name the parts, find the whole, say the stem, write ___ + ___ = ___. Leave the ★★★ questions until the stem is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 red, 3 yellow: the whole is 8. 5 + 3 = 8. Shows: combines 2 parts and writes the whole.</li><li>Parts 4 and 5: the whole 9 goes in the top circle. Shows: knows the whole is both parts together, the biggest number.</li></ul>
<h4>Show call</h4><p>Show a two-color ten frame (4 red, 4 yellow): “What are the parts? What is the whole? Say the addition sentence.” (4 + 4 = 8)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. More practice is on the Extra Practice sheet.</p>
<h4>Sentence stem</h4><p>“One part is ___. The other part is ___. The whole is ___.” “___ plus ___ is equal to ___.”</p><h4>Support</h4><p>Ten frames, two-color counters and cubes on the tables. Students can put counters on the printed ten frames.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “The next number is ___.” “___ is bigger.”",
    tier2="Read every box aloud. Let students point first. Help: count along a number track; line up 2 real pencils at one end; find both numbers on a number track; touch each ten rod and say “10, 20, 30, 40”, then count the ones.",
    watch="Box 4: counting every cube in a rod as 1. Response: “A rod is 1 ten. Count the rods in tens. Then the ones.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read a ten frame. The top row is full.",
        steps=["Look at the top row.", "Say: “A full row is 5.”", "Write 5."],
        tools=[TFT(5)],
        point="A full row of a ten frame is 5, because each row has 5 spaces.", say="“How many? How do you know?”", student="“5. The top row is full.”", tier2="Count once, then say: “A full row is always 5.”",
        ell="Teach “full row”: run your hand along the row. Frame: “The row is full. It is 5.”", watch="Counting each counter every time. Response: “The row is full. A full row is 5. Say it with me.”"),
    _gd(intro="In this problem one space is empty.",
        steps=["Find the empty space.", "Say: “A full frame is 10.”", "One less than 10 is 9. Write 9."],
        tools=[TFT(9)],
        point="One space empty in a ten frame is 9, because a full frame is 10.", say="“How many spaces are empty? So how many counters?”", watch="Counting all from 1. Response: “The frame holds 10. One is empty. 9.”",
        ell="Point to the gap and say “empty”. Frame: “One space is empty. There are ___.”", tier2="Forced choice: “Is it 9 or 10?” Then put a finger in the empty space."),
    _gd(intro="In this problem the whole is 7. One part is 5. We find the other part.",
        steps=["Point to the whole: 7.", "Point to the part: 5.", "Count on from 5 to 7: “6, 7.”", "Write 2."],
        tools=[PW(7, [5, "?"]), TFT(7)],
        point="Find a missing part within 10. The 2 parts together make the whole.", say="“The whole is 7. One part is 5. What is the other part?”", tier2="Build 7 with counters, cover 5.",
        ell="Point to the big circle: “whole”. Point to the small circles: “part, part.” Students echo.", watch="Writing 12 (adding 7 and 5). Response: “7 is the whole, all of it. 5 is one part. What is left?”",
        stuck="Gate: if bonds within 10 are not secure, run the instructional assistant pre-teach (4 yellow and 6 red on a ten frame) before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will add together. We put 2 parts together to find the whole.",
                       steps=["Point to the red part: 5.", "Point to the yellow part: 2.", "Sweep both: the whole is 7.", "Say the stem together."],
                       tools=[PW(7, [5, 2]), TFT(5, 2)],
                       point="Addition brings 2 parts together to make the whole. The ten frame and the part-whole model show the same 5, 2 and 7.",
                       ell="Pre-teach 3 words only: part, whole, in all. Hold up 2 groups: “part, part.” Push them together: “whole.”",
                       student="“One part is ___. The other part is ___. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build 2 groups with two-color counters on a real ten frame before any writing.",
                       watch="Pointing to a part as the whole. Response: “The whole is all of them. Which is biggest?”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we make a tower with 2 colors.",
        steps=["Count the red cubes: 5.", "Count the green cubes: 2.", "Count the whole tower: 7.", "Write 5 + 2 = 7."],
        tools=[PW(7, [5, 2]), {"k": "counters", "n": 5, "color": "red"}],
        point="A tower in 2 colors shows 2 parts and a whole. The whole tower is both colors together.", say="“5 red. 2 green. The whole tower is 7.”", student="“One part is 5. The other part is 2. The whole is 7.”",
        ell="Point to each part before you say the number; students echo.", watch="Reading 5 + 2 = 7 as “5 and 2 makes 7”. Response: “Say: is equal to.”",
        tier2="Give each student 5 red and 2 green cubes to build the same tower and touch-count."),
    _gd(intro="In this problem we have dogs and a cat. We find how many animals in all.",
        steps=["Count the dogs: 5 (a full row).", "Count the cat: 1.", "Count on: 6.", "Write 5 + 1 = 6."],
        tools=[TFT(5, 1), PW(6, [5, 1])],
        point="Combine 2 groups of animals: the whole is all of them. A full row is 5, so we count on.", say="“How many dogs? How many cats? How many in all?”", student="“There are 6 animals in all. 5 + 1 = 6.”",
        ell="Name the pictures first: dog, cat. Students repeat.", tier2="Put real counters on the dogs (red) and the cat (yellow).",
        watch="Answering 5 or 1 (one group only). Response: “That is the dogs. In all means dogs and the cat.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find how many candies in all.",
        steps=["Count the pink: 2.", "Count the green: 4.", "Say the stem with a partner.", "Write 2 + 4 = 6."],
        tools=[TFT(2, 4), PW(6, [2, 4])],
        point="Name the 2 parts by color, then the whole. Each color is one part.", say="“How many pink? How many green? How many in all?”", ell="Partners say the stem together, then one alone.", watch="Saying only one part (4). Response: “That is the green part. Count the pink part too.”",
        tier2="Put a pink counter and a green counter on matching candies, then count each color."),
    _gd(intro="In this problem we find how many cars in all.",
        steps=["Count the red cars: 3.", "Count the yellow cars: 6.", "One space is empty, so 9.", "Write 3 + 6 = 9."],
        tools=[TFT(3, 6), PW(9, [3, 6])],
        point="One space empty means 9: use the ten frame, because a full frame is 10.", say="“How many spaces are empty? So how many cars?”", student="“There is one space, so there are 9 cars.”",
        tier2="Cover the frame and uncover it: “Full or one space?”", ell="Name “red cars” and “yellow cars”; point and students echo. Frame: “There are ___ cars in all.”",
        watch="Answering 10 (seeing a nearly full frame as full). Response: “Find the empty space. Full is 10, so this is?”"),
    _gd(intro="In this problem we draw counters for the candies.",
        steps=["Draw 6 yellow counters.", "Draw 1 green counter.", "Count on from 6: 7.", "Write 6 + 1 = 7."],
        tools=[TFT(6, 1), {"k": "counters", "n": 6, "color": "yellow"}],
        point="Draw counters to show a story, then add. Each counter is one candy.", say="“Draw 6 yellow first. Now draw 1 green. How many in all?”", tier2="Place real counters first, then draw them.",
        watch="Mixing the colors. Response: “Draw all the yellow first. Then draw the green.”", stuck="Read one sentence at a time and draw after each one.",
        ell="Hold up a yellow and a green crayon as you read each color. Students repeat the color words."),
    _gd(intro="In this problem Lulwa says the whole is 10. We find the whole.",
        steps=["Point to the parts: 2 and 3.", "Put the parts together: 5.", "Write 5 in the top circle and in the box.", "Say: “Lulwa is wrong. The whole is 5.”"],
        tools=[PW("?", [2, 3]), TFT(2, 3)],
        point="Do not count the whole as a part. The whole is made from the parts.", say="“Which are the parts? Which is the whole?”", student="“Lulwa is wrong. The parts are 2 and 3. The whole is 5.”",
        watch="Adding 2 + 3 + 5 = 10. Response: “The whole is made from the parts. Do not count it twice.”", reveals="Knows the whole is the total of the parts.",
        ell="Teach “right” (thumbs up) and “wrong” (thumbs down). Frame: “Lulwa is wrong. The whole is ___.”", tier2="Build 2 and 3 with cubes, push them together and count: 5, not 10."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find how many bears in all.",
        point="Count each part, then in all. The white bears and the brown bears are the 2 parts.", tier2="Put real counters on the bears.", steps="1. Count the white bears: 4. 2. Count the brown bears: 3. 3. Count on from 4: “5, 6, 7.” 4. Write 4 + 3 = 7.",
        tools=[TFT(4, 3), PW(7, [4, 3])],
        tell="“Count one color, then the other. In all means all the bears.”", ell="Point and say “white bears”, “brown bears”, “in all”. Frame: “There are ___ bears in all.”",
        watch="Answering 4 (one part). Response: “That is the white part. Now the brown part. How many in all?”"),
    _gd(intro="In this problem we find how many balls in all.",
        point="A full row is 5, so 2 full rows are 10.", watch="Counting all from 1. Response: “The yellow row is full: 5. The blue row is full too.”", steps="1. The yellow row is full: 5. 2. The blue row is full: 5. 3. Count on the blue: “6, 7, 8, 9, 10.” 4. Write 5 + 5 = 10.",
        tools=[TFT(5, 5), PW(10, [5, 5])],
        tell="“Look for the full rows first. A full row is 5.”", ell="Run your hand along the full row: “full row, 5.” Students echo.", tier2="Cover the yellow row with a card that says 5, then count on the blue."),
    _gd(intro="In this problem we find the whole. The parts are 6 and 2.",
        point="Part-whole: the whole goes in the top circle, because it is all of them.", watch="Writing a part in the whole circle. Response: “The whole is the biggest. It is all of them.”",
        steps="1. Count the red part: 6. 2. Count the yellow part: 2. 3. Put them together: 8. 4. Write 8 in the top circle and in the box.",
        tools=[PW("?", [6, 2]), TFT(6, 2)],
        tell="“The parts are in the small circles. The whole goes in the big circle.”", ell="Point: “big circle, whole”, “small circles, parts”. Students point and say it back.",
        tier2="Put real counters in the part circles, then slide them all into the whole circle and count."),
    _gd(intro="In this problem we draw 1 blue car and 8 red cars.",
        point="★★ Draw 2 parts from a story. Each counter is one car.", ell="Read the story aloud twice. Point: blue, red.", tier2="Use real counters, then draw.",
        steps="1. Draw 1 blue counter. 2. Draw 8 red counters. 3. One space is empty: 9. 4. Write 1 + 8 = 9.",
        tools=[TFT(1, 8), PW(9, [1, 8])],
        tell="“Draw one part, then the other part. Then count them all.”",
        watch="Drawing 8 and stopping, or losing count in the frame. Response: “Fill the top row first: 5. Then keep going.”"),
    _gd(intro="In this problem Tariq has 3 apples and 7 pears. We draw counters.",
        point="★★ Draw 2 parts from a story: 3 and 7. A full frame shows 10.", watch="Drawing 7 apples. Response: “Read it again. How many apples? How many pears?”", reveals="Can turn words into a picture.",
        steps="1. Draw 3 counters for apples. 2. Draw 7 counters for pears. 3. Is the frame full? Yes: 10. 4. Write 3 + 7 = 10.",
        tools=[TFT(3, 7), PW(10, [3, 7])],
        tell="“A full frame is 10. Look to see if your frame is full.”", ell="Show a picture of an apple and a pear; students say “apple”, “pear”. Frame: “Tariq has ___ pieces of fruit.”",
        tier2="Use 2 colors of real counters: one color for apples, one for pears."),
    _gd(intro="In this problem Rashid has 1 dog and 4 cats. We find how many pets.",
        point="★★ Story with no ten frame: use the part-whole model. Pets means all of them.", ell="Act it out: 1 cube for the dog, 4 cubes for the cats.", stuck="Draw 1 dot and 4 dots, then count all.",
        steps="1. The dog is one part: 1. 2. The cats are the other part: 4. 3. Put them together: 5 pets. 4. Write 5 in the whole and 1 + 4 = 5.",
        tools=[PW("?", [1, 4]), TFT(1, 4)],
        tell="“Pets means the dog and the cats together. That is the whole.”", tier2="Put 1 cube and 4 cubes in the part circles and slide them up into the whole.",
        watch="Writing 4 or 1 in the whole. Response: “Pets means all of them. Dogs and cats together.”"),
    _gd(intro="In this problem Ahmed says 2 + 7 = 8. We check.",
        point="★★★ Check the whole: count the picture, because the picture shows the truth.", student="“Ahmed is wrong. 2 + 7 = 9.”", reveals="Checks a sentence against a picture. Skip if overloaded.",
        steps="1. Count the red: 2. 2. Count the yellow: 7. 3. One space is empty, so there are 9. 4. 9 is not 8. Circle No.",
        tools=[TFT(2, 7), PW(9, [2, 7])],
        tell="“Count the picture yourself. Does it match what Ahmed says?”", ell="Thumbs up for right, thumbs down for wrong. Frame: “Ahmed is wrong. 2 + 7 = ___.”",
        tier2="Build 2 + 7 with real counters and count them before deciding.", watch="Agreeing with Ahmed without counting. Response: “Do not trust Ahmed. Count and check.”"),
    _gd(intro="In this problem we make our own 2 parts. The whole is 6.",
        point="★★★ Make your own 2 parts of 6. Many pairs of parts make the same whole.", tier2="Use two-color counters on the frame first, then color.", reveals="Knows many pairs of parts make the same whole. Skip if overloaded.",
        steps="1. Color some counters red. 2. Color more counters yellow. 3. Stop when there are 6 in all. 4. Write your 2 parts: ___ + ___ = 6.",
        tools=[PW(6, ["?", "?"]), TFT(6)],
        tell="“There are lots of right answers. The whole must be 6.”", ell="Frame: “One part is ___. The other part is ___. The whole is 6.” Partners compare their answers.",
        watch="Coloring 6 in one color and 6 in the other (12). Response: “Count them all. The whole is only 6.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the whole. 5 red and 3 yellow.",
        steps=["Count the red: 5.", "Count on the yellow: 6, 7, 8.", "Write 8."],
        tools=[TFT(5, 3)],
        point="Combine 2 parts and write the whole.", reveals="Writes 8. Students who write 3 or 5 as the whole need tomorrow's pre-teach.",
        ell="Read the question aloud and point to red, then yellow. Students may say the stem before they write.", tier2="Read aloud twice; keep real counters on the table.",
        watch="Writing a part as the whole. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem the parts are 4 and 5. We write the whole.",
        steps=["Point to the parts: 4 and 5.", "Count on from 5: 6, 7, 8, 9.", "Write 9 in the top circle."],
        tools=[PW("?", [4, 5])],
        point="The whole goes in the top circle: it is both parts together, so it is the biggest.", reveals="Writes 9 in the top circle. Students who write 1 or put 9 in a part circle need part-whole work with real counters.",
        ell="Read the question aloud. Point: “top circle, whole”. Students point and say “whole”.", tier2="Read aloud; let them build 4 and 5 with cubes and push them together.",
        watch="Writing 1 (the difference) or 45. Note it for part-whole work tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'Write the next number.<div class="vis">{trk([15, 16, 17, None], cell=62, h=58, fs=27)}</div>', a="18", slide="Write the next number: 15, 16, 17, ___",
         strand="Counting", when="fluency", calc=False),
    dict(q=f'Circle the <b>longer</b> pencil.<div class="vis">{wpencils(210, 120)}</div>', a="the top pencil", slide="Circle the longer pencil.",
         strand="Length", when="last term", calc=False),
    dict(q=f'Circle the <b>bigger</b> number.{choices([12, 18])}', a="18", slide="Circle the bigger number: 12 or 18.",
         strand="Compare", when="last month", calc=False),
    dict(q=f'Count the tens and ones.<div class="vis">{vrods(4, s=16, ones=2)}</div><p class="big">{SBOX}</p>', a="42", slide="Count the tens and ones. What is the number?",
         strand="Tens and ones", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will add together. We put 2 parts together to find the whole."

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


TFA = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}


def AT(a, b, what):
    """support card for 'a and b in all' with real objects and a part-whole drawing"""
    return S([f"Put {a} counters of one color and {b} of another on a ten frame.", "Count one part, then the other part.", f"Count them all: {a + b}."],
             [f"Draw a part-whole model: {a} and {b} in the parts.", f"Draw {a} dots and {b} dots. Count all: {a + b}."],
             f"“The parts are {a} and {b}. Together they make the whole: {a + b} {what}.”", [TFA(a, b), PW(a + b, [a, b])])


add_support(L, {
    "prereq": [
        S(["Put 5 counters in the top row of a ten frame.", "Count them once: 5."], ["Draw a ten frame. Fill the top row with dots.", "A full row is 5."],
          "“A full row is always 5, so we know it without counting.”", [TFT(5)]),
        S(["Put 9 counters on a ten frame.", "Point to the 1 empty box.", "10 boxes, 1 empty: 9."], ["Draw a full ten frame.", "Rub out 1 dot. 10, 1 empty: 9."],
          "“A full frame is 10. 1 space empty is 1 less: 9.”", [TFT(9), {"k": "numbertrack", "from": 5, "to": 10, "marker": 10}]),
        S(["Put 7 cubes in the whole circle.", "Move 5 cubes into one part.", "The cubes left go in the other part: 2."], ["Draw 7 dots.", "Ring 5. Count the dots not ringed: 2."],
          "“The whole is 7. 5 is one part, so the other part is what is left: 2.”", [PW(7, [5, "?"]), TFA(5, 2)]),
    ],
    "ido": [
        S(["Build a tower: 5 red cubes, then 2 green cubes.", "Count the red: 5. Count the green: 2.", "Count the whole tower: 7."], ["Draw a tower of 5 red and 2 green squares.", "Write 5 and 2 in the parts and 7 in the whole."],
          "“2 parts, one tower. The whole tower is 7.”", [PW(7, [5, 2]), TFA(5, 2)]),
        AT(5, 1, "animals"),
    ],
    "wedo": [
        AT(2, 4, "sweets"),
        S(["Put 3 red and 6 yellow counters on a ten frame.", "Point to the 1 empty box.", "A full frame is 10, 1 empty: 9."], ["Draw 3 red dots and 6 yellow dots on a ten frame.", "Count all: 9."],
          "“3 red and 6 yellow make 9 cars. 1 space is empty, so it is 1 less than 10.”", [TFA(3, 6), PW(9, [3, 6])]),
        AT(6, 1, "sweets"),
        S(["Put 2 cubes and 3 cubes in the part circles.", "Push them into the whole circle.", "Count: 5, not 10."], ["Draw 2 dots and 3 dots.", "Count all the dots once: 5."],
          "“The whole is made of the parts. We count each cube once: 5.”", [PW("?", [2, 3]), TFA(2, 3)]),
    ],
    "youdo": [
        AT(4, 3, "bears"),
        S(["Put 5 yellow and 5 blue counters on a ten frame.", "Both rows are full: 10."], ["Draw 5 dots and 5 dots in 2 rows.", "Count all: 10."], "“5 and 5 fill the frame: 10 balls.”",
          [TFA(5, 5), PW(10, [5, 5])]),
        S(["Put 6 red and 2 yellow counters on a ten frame.", "Push them into the whole circle of a part-whole mat.", "Count all: 8."], ["Draw 6 dots and 2 dots.", "Write 8 in the top circle."],
          "“6 and 2 are the parts. The whole goes in the top circle: 8.”", [PW("?", [6, 2]), TFA(6, 2)]),
        AT(1, 8, "cars"),
        AT(3, 7, "pieces of fruit"),
        AT(1, 4, "pets"),
        S(["Put 2 red and 7 yellow counters on a ten frame.", "Count all: 9.", "1 box is empty, so it is not 10."], ["Draw 2 dots and 7 dots.", "Count all: 9, not 8."],
          "“2 and 7 make 9. Ahmed is wrong.”", [TFA(2, 7), PW(9, [2, 7])]),
        S(["Take 6 cubes.", "Split them into 2 piles: 2 and 4.", "Push them back together: 6. Try 1 and 5, 3 and 3."], ["Draw 6 dots on a ten frame.", "Color some red and the rest blue."],
          "“We can split 6 into 2 parts in many ways. The whole is still 6.”", [PW(6, ["?", "?"]), TFT(6)]),
    ],
    "exit": [
        AT(5, 3, "counters"),
        S(["Put 4 cubes and 5 cubes in the part circles.", "Push them into the whole. Count: 9."], ["Draw 4 dots and 5 dots.", "Count all: 9. Write 9 in the top circle."],
          "“4 and 5 are the parts. The whole is 9.”", [PW("?", [4, 5]), TFA(4, 5)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count on from 15.", steps=["Say 15, 16, 17.", "Say the next number: 18.", "Write 18."],
        point="Counting on, each number is 1 more: 17, then 18.", ell="Frame: “15, 16, 17, 18.”",
        tier2="Point along a number track as you say each number.", watch="Writing 81. Response: “1 ten first, then 8: 18.”",
        tools=[{"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}],
        support=S(["Show 1 ten rod and 7 cubes: 17.", "Add 1 cube: 18."], ["Draw the track 15, 16, 17, ___.", "Jump on 1 box: 18."],
                  "“1 more than 17 is 18.”", [{"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}, {"k": "bundles", "tens": 1, "ones": 8}])),
    _gd(intro="In this box we compare 2 pencils.", steps=["Look at the ends: they line up.", "Look at the other ends.", "Circle the pencil that goes further: the top one."],
        point="When the ends line up, the longer pencil goes further.", ell="Frame: “The top pencil is longer.”",
        tier2="Lay 2 real pencils side by side.", watch="Circling the bottom pencil. Response: “Which one goes further?”",
        tools=[{"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}],
        support=S(["Lay 2 pencils with the ends lined up.", "Run a finger to the other ends."], ["Draw 2 lines that start at the same place.", "Ring the one that goes further."],
                  "“Line up the ends. The one that goes further is longer.”",
                  [{"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we find the bigger number: 12 or 18.", steps=["Both have 1 ten.", "Compare the ones: 2 and 8.", "8 is more, so circle 18."],
        point="12 and 18 both have 1 ten, so the ones tell which is bigger.", ell="Frame: “18 is bigger than 12.”",
        tier2="Find 12 and 18 on a number track.", watch="Circling 12. Response: “Which comes later when we count?”",
        tools=[{"k": "compare", "a": 12, "b": 18}],
        support=S(["Build 12 and 18 with a ten rod and cubes.", "Line up the rods. Compare the cubes: 2 and 8."], ["Draw a track 10 to 20.", "Ring 12 and 18. 18 is further along."],
                  "“Same tens. 8 ones is more than 2 ones, so 18 is bigger.”", [{"k": "compare", "a": 12, "b": 18}, {"k": "numbertrack", "from": 10, "to": 20}])),
    _gd(intro="In this box we count tens and ones.", steps=["Touch each rod: 10, 20, 30, 40.", "Count on the ones: 41, 42.", "Write 42."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “4 tens and 2 ones is 42.”",
        tier2="Lay real rods and cubes on the picture.", watch="Writing 24. Response: “Tens first: 4 tens, then 2 ones: 42.”",
        tools=[{"k": "bundles", "tens": 4, "ones": 2}],
        support=S(["Put 4 tens rods and 2 cubes on the table.", "Touch the rods: 10, 20, 30, 40. Touch the cubes: 41, 42."], ["Draw 4 long sticks and 2 dots.", "Write 10, 20, 30, 40 under the sticks. Count on."],
                  "“4 tens is 40. 2 more ones make 42.”", [{"k": "bundles", "tens": 4, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 42}])),
]

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
# R7/qw7 merge (page cap 4): K pictures stay full size, so the I Do model is on the slides only too
L["ido"][0]["sheet"] = False

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}, {"k": "numberline", "from": 15, "to": 18, "labels": "all", "marks": [{"at": 18, "show": "?", "answer": 18}]}, {"k": "numcards", "from": 15, "to": 18, "hide": [18]}],
        [{"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}, {"k": "matchline", "a": 9, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [9, 5]}],
        [{"k": "cube", "towers": [12, 18, 12]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [12, 18, 12]}, {"k": "compare", "a": 12, "b": 18}],
        [{"k": "bundles", "tens": 4, "ones": 2}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 42, "frames": 5}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 5}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "partwhole", "whole": 7, "parts": [5, "?"]}, {"k": "partmat", "whole": 7, "parts": [5, 2], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 7}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 7, "parts": [5, 2]}, {"k": "tenframe", "count": 5, "count2": 2}, {"k": "cube", "towers": [5, 2]}],
        [{"k": "tenframe", "count": 5, "count2": 1}, {"k": "partwhole", "whole": "?", "parts": [5, 1], "answer": 6}, {"k": "cube", "towers": [5, 1]}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 2, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [2, 4], "answer": 6}, {"k": "cube", "towers": [2, 4]}],
        [{"k": "tenframe", "count": 3, "count2": 6}, {"k": "storymat", "scene": "plate", "item": "car", "start": 3, "change": 6, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [3, 6], "answer": 9}],
        [{"k": "tenframe", "count": 6, "count2": 1}, {"k": "storymat", "scene": "plate", "item": "sweet", "start": 6, "change": 1, "action": "together"}, {"k": "partwhole", "whole": "?", "parts": [6, 1], "answer": 7}],
        [{"k": "partwhole", "whole": "?", "parts": [2, 3]}, {"k": "tenframe", "count": 2, "count2": 3}, {"k": "cube", "towers": [2, 3]}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 4, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}, {"k": "cube", "towers": [4, 3]}],
        [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "partwhole", "whole": "?", "parts": [5, 5], "answer": 10}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "partwhole", "whole": "?", "parts": [6, 2]}, {"k": "tenframe", "count": 6, "count2": 2}, {"k": "cube", "towers": [6, 2]}],
        [{"k": "tenframe", "count": 1, "count2": 8}, {"k": "storymat", "scene": "plate", "item": "car", "start": 1, "change": 8, "action": "together"}, {"k": "partwhole", "whole": "?", "parts": [1, 8], "answer": 9}],
        [{"k": "tenframe", "count": 3, "count2": 7}, {"k": "storymat", "scene": "plate", "item": "apple", "start": 3, "change": 7, "action": "together"}, {"k": "partwhole", "whole": "?", "parts": [3, 7], "answer": 10}],
        [{"k": "partwhole", "whole": "?", "parts": [1, 4]}, {"k": "storymat", "scene": "plate", "item": "counter", "start": 1, "change": 4, "action": "together"}, {"k": "tenframe", "count": 1, "count2": 4}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "partwhole", "whole": 6, "parts": ["?", "?"]}, {"k": "tenframe", "count": 2, "count2": 4}, {"k": "cube", "towers": [2, 4]}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 5, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}, {"k": "cube", "towers": [5, 3]}],
        [{"k": "partwhole", "whole": "?", "parts": [4, 5]}, {"k": "tenframe", "count": 4, "count2": 5}, {"k": "cube", "towers": [4, 5]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "bundles", "tens": 1, "ones": 8}, {"k": "numbertrack", "from": 15, "to": 17}),
        ({"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}, {"k": "matchline", "a": 9, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "bundles", "tens": 1, "ones": 2}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 12}),
        ({"k": "bundles", "tens": 4, "ones": 2}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "frame"}),
        ({"k": "tenframe", "count": 9}, {"k": "tenframe", "count": 1}),
        ({"k": "partmat", "whole": 7, "parts": [5, 2], "start": "whole"}, {"k": "dotcards", "n": 7, "layout": "line"}),
    ],
    "ido": [
        ({"k": "cube", "n": 5}, {"k": "partwhole", "whole": 7, "parts": [5, 2]}),
        ({"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 6, "parts": [5, 1]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 2}, {"k": "partwhole", "whole": 6, "parts": [2, 4]}),
        ({"k": "tenframe", "count": 3, "count2": 6}, {"k": "tenframe", "count": 3}),
        ({"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 7, "parts": [6, 1]}),
        ({"k": "partmat", "whole": 5, "parts": [2, 3], "start": "whole"}, {"k": "dotcards", "n": 2, "layout": "line", "parts": [2, 3]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}),
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [5, 5]}),
        ({"k": "partmat", "whole": 8, "parts": [6, 2], "start": "whole"}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [6, 2]}),
        ({"k": "tenframe", "count": 1}, {"k": "partwhole", "whole": 9, "parts": [1, 8]}),
        ({"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}),
        ({"k": "tenframe", "count": 1}, {"k": "partwhole", "whole": 5, "parts": [1, 4]}),
        ({"k": "tenframe", "count": 2, "count2": 7}, {"k": "dotcards", "n": 2, "layout": "line", "parts": [2, 7]}),
        ({"k": "cube", "n": 6}, {"k": "tenframe", "count": 6}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 8, "parts": [5, 3]}),
        ({"k": "partmat", "whole": 9, "parts": [4, 5], "start": "whole"}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 5]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[17, 18, 19], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'numbertrack', 'from': 15, 'to': 18, 'hide': [18]}),
        dict(mode='point', prompt='Point to the longer pencil.', at='top', correct_when='Points to the top pencil', tool={'k': 'unitmeasure', 'items': [{'name': 'top', 'len': 9, 'color': 'red'}, {'name': 'bottom', 'len': 5, 'color': 'blue'}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 18], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'cube', 'towers': [12, 18, 12]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[41, 42, 43], answer=42, correct_when='Shows the 42 card: 42', tool={'k': 'bundles', 'tens': 4, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 7, 'parts': [5, '?']}),
    ],
    "ido": [
        dict(mode='build', prompt='Use counters on the part-whole model to make a tower with 2 colors.', correct_when='Builds it: One part is 5. The other part is 2. The whole is 7. 5 + 2 = 7', tool={'k': 'partwhole', 'whole': 7, 'parts': [5, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many animals with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 5 dogs, 1 cat. 6 animals in all. 5 + 1 = 6', tool={'k': 'tenframe', 'count': 5, 'count2': 1}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many candies with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): One part is 2. The other part is 4. The whole is 6. 2 + 4 = 6', tool={'k': 'tenframe', 'count': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cars with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 cars. 3 + 6 = 9', tool={'k': 'tenframe', 'count': 3, 'count2': 6}),
        dict(mode='build', prompt='Put counters to show it.', correct_when='Builds it: 7 candies. 6 + 1 = 7', tool={'k': 'tenframe', 'count': 6, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. Lulwa is wrong. The parts are 2 and 3. The whole is 5. 2 + 3 = 5', tool={'k': 'partwhole', 'whole': '?', 'parts': [2, 3]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many bears with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 4 white, 3 brown. 7 bears in all. 4 + 3 = 7', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 balls. 5 + 5 = 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 6 + 2 = 8', tool={'k': 'partwhole', 'whole': '?', 'parts': [6, 2]}),
        dict(mode='build', prompt='Put counters to show it.', correct_when='Builds it: 9 cars. 1 + 8 = 9', tool={'k': 'tenframe', 'count': 1, 'count2': 8}),
        dict(mode='build', prompt='Put counters to show it.', correct_when='Builds it: 10 pieces of fruit. 3 + 7 = 10', tool={'k': 'tenframe', 'count': 3, 'count2': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pets with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 pets. 1 + 4 = 5', tool={'k': 'partwhole', 'whole': '?', 'parts': [1, 4]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ahmed right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 2 + 7 = 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='build', prompt='Use counters on the part-whole model to make a whole of 6.', correct_when='Builds it: Any 2 parts, e.g. 2 + 4 = 6, 1 + 5 = 6, 3 + 3 = 6', tool={'k': 'partwhole', 'whole': 6, 'parts': ['?', '?']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 5 + 3 = 8', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
        dict(mode='say', prompt='Say the answer.', frame='9 in the ___ circle.', correct_when='Says it (or points while the adult says it): 9 in the top circle. 4 + 5 = 9', tool={'k': 'partwhole', 'whole': '?', 'parts': [4, 5]}),
    ],
})
