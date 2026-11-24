"""G1 · Lines of symmetry on shapes (vertical lines only, as in WRM).
Sources: WRM Y2 Autumn Block 3 Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Shapes are redrawn as clean svg with a red dashed line where a line is
shown; half shapes to complete sit on squared grids."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g1_shapes import (pic, pics, paper, frame, GAP, GAPS, RED, INK, FILLS,
                             SQUARE, TRI, PENT, HEX, RECT, HOUSE, RIGHT_TRI, ISO, TALL_RECT, DIAMOND, TRAP, HOUSE_R, CROSS,
                             KITE, PARA)


def wsvg(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def vertical_line():
    return svg._svg(120, 120, f'<line x1="60" y1="10" x2="60" y2="110" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')


def two_halves():
    a = f'<polygon points="20,100 70,100 70,15" fill="{FILLS["green"]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    b = f'<polygon points="150,100 100,100 100,15" fill="{FILLS["green"]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return svg._svg(170, 112, a + b)


def half(pts, cols=6, rows=6):
    """half a shape on a grid, with the vertical line of symmetry at x = cols / 2."""
    return paper(cols, rows, 30, draw=[dict(p=pts, closed=False)], vline=cols // 2, minh=40)


def cpl():
    return frame(f'{BOX} sides and {BOX} vertices')


L = dict(
    id="G1_Lines_of_symmetry_on_shapes", warm_h=30, check_h=46,
    tools=["grid", "dots", "timer"],
    grade="Grade 1",
    title="Lines of symmetry on shapes",
    ican="I can find and draw a vertical line of symmetry on a shape.",
    ccss="1.G.A.1, 4.G.A.3",
    wrm="WRM Year 2 · Autumn Block 3 · Step 5",
    warm_domains=["Add", "Place value", "Subtract", "Count"],
    warm=[
        dict(low=dict(q=f'<p class="big">5 tens 3 ones = {SBOX}</p>', a="53", slide="5 tens 3 ones = ___"),
             high=dict(q=f'Count in 10s.<p class="big">46, 56, 66, {SBOX}</p>', a="76", slide="Count in 10s: 46, 56, 66, ___")),
        dict(low=dict(q=f'<p class="big">7 + 3 = {SBOX}</p>', a="10", slide="7 + 3 = ___"),
             high=dict(q=f'<p class="big">53 + 24 = {SBOX}</p>', a="77", slide="53 + 24 = ___")),
        dict(low=dict(q=f'How many months are in a year?<p class="big">{SBOX} months</p>', a="12", slide="How many months are in a year? ___ months"),
             high=dict(q=f'What month is 2 months after <b>October</b>?{choices(["December", "November"])}', a="December", slide="What month is 2 months after October? December or November?")),
        dict(low=dict(q=f'How many 1 dh coins make 5 dh?<p class="big">{SBOX} coins</p>', a="5", slide="How many 1 dh coins make 5 dh? ___ coins"),
             high=dict(q=f'Two 10 dh coins and three 1 dh coins =<p class="big">{SBOX} dirhams</p>', a="23", slide="Two 10 dh coins and three 1 dh coins = ___ dirhams")),
    ],
    prereq=[
        dict(q=f'Is this line vertical or horizontal? <div class="vis">{vertical_line()}</div>{choices(["vertical", "horizontal"])}', a="vertical", slide="Is this line vertical or horizontal?"),
        dict(q=f'Are the two halves the same? <div class="vis">{two_halves()}</div>{yes_no()}', a="Yes (one is a mirror of the other)", slide="Are the two halves the same?"),
        dict(q=f'What is this shape called? <div class="vis">{pic(RECT, 100, "blue", write=False)}</div>{choices(["rectangle", "circle"])}', a="rectangle", slide="What is this shape called? rectangle or circle?"),
    ],
    intro=dict(
        vocab=[("symmetrical", "the same on both sides"), ("vertical", "straight up and down"), ("line of symmetry", "the fold line where the halves match")],
        svg=pic(HOUSE, 120, "orange", vline=1, write=False),
        rule="Draw a line straight up and down, in the middle. Fold on the line: do both halves match?",
        stem="This shape is symmetrical because both sides are the same.",
    ),
    ido=[
        dict(prompt="Fold on the line. Do both halves match?", svg=pic("oval", 150, "blue", vline=0, write=False),
             work=yes_no() + frame(f'Both sides are the {GAP}'), a="Yes. It is symmetrical because both sides are the same.",
             notes="Hold up a paper oval with a vertical line. SAY: 'Vertical means straight up and down.' Fold on the line. ASK: 'Do the halves land on top of each other?' (Yes.) SAY: 'This shape is symmetrical because both sides are the same.' Students repeat."),
        dict(prompt="Find the shapes with a vertical line of symmetry. Color the box.",
             svg=pics([dict(p=RIGHT_TRI, fill="blue"), dict(p=CROSS, fill="orange", vline=1.5), dict(p=ISO, fill="green", vline=1)], size=100, per=3, box="side", gap=40),
             a="B and C (the cross and the triangle). A has no vertical line of symmetry.",
             notes="Fold each paper shape on a vertical line. The right-angled triangle: the halves do not match. The cross and the triangle: they match. ASK: 'What happens if you turn A round?' (It still has no vertical line of symmetry.)"),
    ],
    wedo=[
        dict(prompt="Tiny drew this line. Is it a line of symmetry?", svg=pic(PARA, 175, "green", vline=1.3, write=False),
             work=yes_no(), a="No. The two sides are not the same.",
             notes="SAY: 'Tiny says: I started in the middle, so it is right.' ASK: 'Fold on the line. Do the halves match?' (No: the slanted sides lean the same way, so the halves do not land on top of each other.) SAY: 'A middle line is not always a line of symmetry. Fold to check.'"),
        dict(prompt="Draw the vertical line of symmetry.", svg=wsvg(svg.side_by_side(pic(HOUSE, 120, "pink", write=False), pic(DIAMOND, 120, "yellow", write=False), gap=50)),
             a="a line straight down the middle of each shape, from the top vertex to the bottom",
             notes="ASK: 'Where is the middle? Put your finger on the top vertex.' Draw with a ruler, straight up and down, from top to bottom. ASK: 'Is it vertical? Is it in the middle? Fold: do the halves match?'"),
        dict(prompt="Dora and Mo drew these lines. Both right?",
             svg=svg.side_by_side(paper(6, 6, 26, draw=[dict(p=[(3, 0.5), (5.5, 3), (3, 5.5), (0.5, 3)], fill="yellow")], vline=3, write=False),
                                  paper(6, 6, 26, draw=[dict(p=[(1, 1), (5, 1), (5, 5), (1, 5)], fill="blue")], vline=3, write=False), gap=30),
             work=yes_no(), a="Yes. Both lines are vertical and both sides are equal.",
             notes="ASK: 'Each child drew a shape with 4 sides and a vertical line of symmetry. Are they both correct?' Count squares on each side of the line: the same. SAY: 'Both sides are equal, so both are correct.'"),
        dict(prompt="Ron says this picture is symmetrical. Agree?",
             svg=pic(PENT, 140, "grey", dots=[(-0.38, -0.05, RED), (0.38, -0.05, "#f2c418"), (-0.3, 0.45, "#f2c418"), (0.3, 0.45, RED)], vline=0, write=False),
             work=yes_no() + frame(f'The dots do not {GAPS}'), a="No. The pentagon shape is symmetrical, but the dots do not match, so the picture is not.",
             notes="SAY: 'Ron knows a pentagon is symmetrical.' ASK: 'Fold on the line. Does red land on red?' (No, red lands on yellow.) SAY: 'The outline matches, but the picture does not.' ASK: 'How could we make it symmetrical?' (Swap two dots.)"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Find the shapes with a vertical line of symmetry. Color the box.",
             svg=pics([(RECT, "yellow"), ("circle", "blue"), (RIGHT_TRI, "pink"), (SQUARE, "green"), (ISO, "purple"), (HOUSE_R, "orange")], size=120, per=6, box="side"),
             a="A, B, D and E. C and F have no vertical line of symmetry."),
        dict(stars=1, prompt="Draw the vertical line of symmetry.", svg=wsvg(svg.side_by_side(pic(TRAP, 120, "blue", write=False), pic(KITE, 120, "green", write=False), gap=50)),
             a="a vertical line down the middle of each shape"),
        dict(stars=1, prompt="Draw the vertical line of symmetry.", svg=wsvg(svg.side_by_side(pic(HEX, 120, "pink", write=False), pic(PENT, 120, "yellow", write=False), gap=50)),
             a="a vertical line down the middle of each shape"),
        dict(stars=2, wide=True, prompt="Jo drew these lines. Find the correct ones. Color the box.",
             svg=pics([dict(p=RECT, fill="purple", vline=1.2), dict(p=ISO, fill="blue", vline=1), dict(p=HOUSE, fill="green", vline=0.55),
                       dict(p="circle", fill="green", vline=0.45), dict(p=TRAP, fill="pink", vline=1.3), dict(p=RIGHT_TRI, fill="yellow", vline=1)], size=120, per=6, box="side"),
             a="A, B and E. C and D are not in the middle; F has no vertical line of symmetry."),
        dict(stars=2, prompt="Complete the shape. Count.", svg=half([(3, 0.5), (5, 5.5), (3, 5.5)]), work=cpl(), a="a triangle: 3 sides and 3 vertices"),
        dict(stars=2, prompt="Complete the shape. Count.", svg=half([(3, 0.5), (5, 2.5), (5, 5.5), (3, 5.5)]), work=cpl(), a="a pentagon: 5 sides and 5 vertices"),
        dict(stars=3, prompt="Complete the shape. Count.", svg=half([(3, 1), (5, 1), (5, 2), (4, 2), (4, 5), (3, 5)]), work=cpl(), a="a T shape: 8 sides and 8 vertices"),
        dict(stars=3, prompt="Draw a shape with 6 sides and this line of symmetry.", svg=paper(6, 6, 30, vline=3, minh=40), a="e.g. a hexagon with its middle on the line, the same on both sides"),
    ],
    exit=[
        dict(wide=True, prompt="Draw the vertical line of symmetry.", svg=wsvg(svg.side_by_side(pic(TALL_RECT, 120, "blue", write=False), pic(ISO, 120, "orange", write=False), gap=50)),
             work=frame(f'Both sides are the {GAP}'), a="a vertical line down the middle of the rectangle and of the triangle. Both sides are the same."),
        dict(wide=True, prompt="Does this triangle have a vertical line of symmetry?", svg=pic(RIGHT_TRI, 130, "green"),
             work=yes_no() + frame(f'When I fold it, the sides do not {GAPS}'), a="No. When I fold it, the two sides do not match."),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 5 · Lines of symmetry on shapes"
L["guide_url"] = "https://drive.google.com/file/d/1PNkVsauJOQjcRLREKu7pwrdwbu0VxZ2z/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A shape has a vertical line of symmetry when a straight up-and-down line splits it into two halves that match like a mirror: “This shape is symmetrical because both sides are the same when folded on the line.”</p>
<div class="dnm"><b>Do not miss:</b> only vertical lines today. The line must be exactly in the middle. Fold (or use a mirror) to check: never “it looks the same”.</div>
<h4>Key model</h4><p>Fold a cut-out shape on the line, or stand a mirror on the line.</p>
<h4>Avoid</h4><p>Horizontal or diagonal lines of symmetry (not this step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Review only: add facts, 10 less, subtract tens, count in 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Vertical versus horizontal.</li><li>Matching halves.</li><li>Name a shape: rectangle.</li></ul>
<div class="dnm"><b>Gate:</b> if children can not tell a vertical line from a horizontal one, the rest fails. Do the building, horizon and lift warm-up (WR slides) until “vertical = up and down” is secure.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>symmetrical</b> = the same on both sides</li><li><b>vertical</b> = straight up and down</li><li><b>line of symmetry</b> = the fold line where the halves match</li></ul>
<h4>Teacher words</h4><ul><li>“Is the line vertical, straight up and down?”</li><li>“Fold on the line. Do both halves match?”</li><li>“Is the shape the same on both sides?”</li><li>“Is the line exactly in the middle?”</li></ul>
<h4>Routine</h4><p>See it, fold it, say it, draw it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Fix vertical (up and down) versus horizontal.</li><li>Butterflies: the same on both sides = symmetrical.</li><li>Fold a cut-out shape on the line to test it.</li><li>Look at shapes with the line drawn: does it split into a mirror match?</li><li>Draw the vertical line yourself, exactly in the middle.</li><li>Reason: is the line correct (Tiny)? Can looks fool us (Ron)?</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A folds or holds the mirror, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>“Middle line = symmetrical” (Tiny):</b> “Fold on it: do the halves match?”</li><li><b>“It looks the same” (Ron):</b> “Fold it: is everything on top a match?” The dots do not match.</li><li><b>Line not vertical:</b> “Is it straight up and down? Today only vertical counts.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers, mirrors and cut-out shapes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: fold to test, identify, draw a vertical line. Leave the ★★★ complete-the-shape and the 6-sided drawing until the vertical line is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Draw the vertical line on a rectangle and a triangle. Shows: accurate, central, top-to-bottom line.</li><li>A right-angled triangle: no vertical line of symmetry. Shows: identifies and justifies by folding.</li></ul>
<h4>Show call</h4><p>A square (correct line) and an off-center line on a triangle: “Which has a correct vertical line of symmetry? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“This shape is symmetrical because both sides are the same.” “I know this is a line of symmetry because it folds onto itself.”</p><h4>Support</h4><p>Cut-out shapes to fold, small mirrors, rulers.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, base 10 blocks and a hundred square.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we say if a line is vertical or horizontal.", point="Vertical means straight up and down.", say="“Show me a vertical line with your arm.”", ell="Gesture: arm up and down for vertical, flat across for horizontal.",
        tier2="Point to a door edge (vertical) and the floor line (horizontal).", watch="Mixing the two words. Response: “Vertical: like a tall building.”",
        stuck="Gate: if vertical is not secure, repeat the building, horizon and lift warm-up first."),
    _gd(intro="In this problem we check if 2 halves are the same.", point="Two halves can match like a mirror.", say="“Are these two halves the same?”", ell="Frame: “The halves are the same.”",
        tier2="Give two cut halves to put on top of each other.", watch="Saying no because they face different ways. Response: “Flip one over. Do they match?”"),
    _gd(intro="In this problem we name a shape.", point="Name a common shape: rectangle.", say="“What is this shape called?”", ell="Forced choice: point to each word as you read it.",
        tier2="Count the sides: 4 sides, 2 long and 2 short.", watch="Calling it a square. Response: “Are all the sides the same length?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: symmetrical, vertical, line of symmetry.", point="A vertical line of symmetry splits a shape into two halves that match like a mirror.",
                       ell="Pre-teach 3 words only: symmetrical, vertical, line of symmetry. Draw a vertical line in the air before explaining.",
                       student="“This shape is symmetrical because both sides are the same.” Rehearse: choral, partner, on your own.",
                       tier2="Every student folds a cut-out shape on the line before any drawing or marking.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we fold an oval on a line.", point="Fold to test: both halves of the oval match.", say="“Fold on the line. Do both halves match?”", student="“This shape is symmetrical because both sides are the same.”",
        ell="Echo the stem twice: choral, then partners.", tier2="Fold a paper oval for real.",
        watch="Saying yes before folding. Response: “Fold it first, then tell me.”"),
    _gd(intro="In this problem we find shapes with a vertical line of symmetry.", point="Some shapes have a vertical line of symmetry and some do not.", steps="1. Find the middle. 2. Fold on a vertical line. 3. Do the halves match? 4. Color the box.", say="“Does it fold onto itself?”",
        student="“The right-angled triangle has no vertical line of symmetry.”", ell="Forced choice: “Match or no match?”", tier2="Fold real cut-outs of all three shapes.",
        watch="Marking the right-angled triangle because it is a triangle. Response: “Fold it. Do the halves match?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check Tiny's line.", point="A line in the middle is not always a line of symmetry.", say="“Fold on Tiny's line. Do the halves match?”", student="“Tiny is wrong. Both sides are not the same.”",
        ell="Frame: “The two sides are not the same.”", tier2="Cut out the shape and fold on Tiny's line.",
        watch="Agreeing because the line is in the middle. Response: “Middle is not enough. The halves must match.”", reveals="Whether students test by folding."),
    _gd(intro="In this problem we draw a vertical line of symmetry.", point="Draw the line from the top vertex straight down the middle.", steps="1. Find the top middle. 2. Ruler straight down. 3. Fold to check.", say="“Is it vertical? Is it in the middle?”",
        ell="Students say “up and down, in the middle” as they draw.", tier2="Mark the top and bottom middle points with dots first, then join with a ruler.",
        watch="A line off to one side. Response: “Count the space on each side. Is it the same?”"),
    _gd(intro="In this problem we check the lines Dora and Mo drew.", point="Different shapes can both have a vertical line of symmetry; count the squares on each side.", say="“Are both children correct? How do you know?”", student="“Both sides are equal, so both are correct.”",
        ell="Frame: “Both sides have ___ squares.”", tier2="Count the squares to the left and right of the line.",
        watch="Thinking the diamond is wrong because it is tilted. Response: “Count each side. Equal?”"),
    _gd(intro="In this problem we check if Ron is right.", point="The outline can be symmetrical but the picture not: the dots must match too.", say="“Fold on the line. Does red land on red?”", student="“It is not symmetrical because the dots do not match.”",
        ell="Teach “match”: the same color in the same place.", tier2="Use a mirror on the line and look at the dots.",
        watch="“It is a pentagon so it is symmetrical” (Ron). Response: “Check everything, not only the outline.”", reveals="Checks the whole image, not only the outline."),
]): p["guide"] = g
_fold = "1. Find the middle at the top. 2. Draw straight down with a ruler. 3. Fold or use a mirror. 4. Do both halves match?"
_comp = "1. Look at the half. 2. Count squares from the line to each vertex. 3. Draw the same on the other side. 4. Count sides and vertices."
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find shapes with a vertical line of symmetry.", point="Fold each shape on a vertical line: color the box if the halves match.", steps="1. Imagine a line straight down the middle. 2. Fold in your head or with a mirror. 3. Match? Color the box.", tell="“Look out for shapes that only match if you fold them the other way.”",
        ell="Students say “match” or “no match” for each letter.", tier2="Give cut-outs of C and F to fold.",
        watch="Marking the arrow (F): it folds top to bottom, not left to right. Response: “Is the fold line straight up and down?”"),
    _gd(intro="In this problem we draw a line of symmetry on 2 shapes.", point="Draw a vertical line of symmetry on a trapezoid and a kite.", steps=_fold, tell="“Find the middle of the top. Go straight down.”",
        ell="Frame: “I know this is a line of symmetry because it folds onto itself.”", tier2="Dot the top and bottom middle points first.",
        watch="A slanted line. Response: “Use a ruler. Straight up and down.”"),
    _gd(intro="In this problem we draw a line of symmetry on a hexagon and a pentagon.", point="Draw a vertical line on a hexagon and a pentagon.", steps=_fold, tell="“The line goes through the middle of the top.”",
        ell="Partner says “vertical, middle” before drawing.", tier2="Give a mirror to check after drawing.",
        watch="A line from vertex to vertex that is not vertical. Response: “Is it straight up and down?”"),
    _gd(intro="In this problem we check the lines Jo drew.", point="★★ Check Jo's lines: vertical, in the middle, and the halves match.", steps="1. Is the line vertical? 2. Is it in the middle? 3. Do the halves match? 4. Color the box only if all three are yes.", tell="“Look out for lines that are not in the middle.”",
        ell="Forced choice per shape: “right or wrong?”", tier2="Count squares or use a ruler to measure each side of the line.",
        watch="Marking C and D because they have a line. Response: “Is it exactly in the middle?”", reveals="Judges a line, not just its presence."),
    _gd(intro="In this problem we complete a shape from its half.", point="★★ Complete a triangle from its half.", steps=_comp, tell="“The other half is a mirror. Same distance from the line.”",
        ell="Frame: “It has ___ sides and ___ vertices.”", tier2="Use a mirror on the line to see the whole shape first.",
        watch="Copying the half the same way round, not mirrored. Response: “Mirror it: the slope goes the other way.”"),
    _gd(intro="In this problem we complete a shape from its half.", point="★★ Complete a pentagon (house) from its half.", steps=_comp, tell="“Count the squares. Make both sides the same.”",
        ell="Name the shape when it is done.", tier2="Put a counter on each vertex of the half, then copy each one across.",
        watch="Counting the line of symmetry as a side. Response: “The dashed line is a fold line, not a side.”"),
    _gd(intro="In this problem we complete a T shape from its half.", point="★★★ Complete a T shape: 8 sides and 8 vertices.", steps=_comp, tell="“Lots of vertices: copy them one at a time.”",
        ell="Students say each step: “across 3, down 1”.", tier2="Copy one vertex at a time; mark each one.",
        watch="Missing a small step. Response: “Count the vertices on each side. Same number?”", reveals="Skip if overloaded."),
    _gd(intro="In this problem we draw a 6-sided symmetrical shape.", point="★★★ Design a 6-sided shape with a vertical line of symmetry.", steps="1. Draw half with 3 sides touching the line at the top and bottom. 2. Mirror it. 3. Count: 6 sides?", tell="“Both sides of the line must be the same.”",
        ell="Frame: “My shape has 6 sides. It is symmetrical.”", tier2="Start from a hexagon tile placed on the line.",
        watch="A shape with the right sides but not symmetrical. Response: “Fold it: do the halves match?”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we draw lines of symmetry on 2 shapes.", point="Draw an accurate vertical line on a rectangle and a triangle.", ell="Read the prompt aloud and gesture “vertical”.", tier2="Allow a ruler and a mirror.",
        watch="Off-center lines. Response tomorrow: dot the top and bottom middle, then join.", reveals="Can draw an accurate vertical line."),
    _gd(intro="In this problem we check a triangle for a line of symmetry.", point="A right-angled triangle has no vertical line of symmetry.", ell="Frame given on the sheet.", tier2="Allow a cut-out to fold.",
        watch="Saying yes because it is a triangle. Response: fold it in front of the student.", reveals="Identifies and justifies by folding."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 boxes, 1-2 easier, 3-4 harder (Tim, 24 Nov). Never today's skill.
L["warm4"] = [
    dict(q='<p class="big">5 + 5 =</p>', a="10", slide="5 + 5 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Find 10 less.<div class="vis">{svg.base10(5, 8)}</div><p class="frame">10 less than 58 is {BOX}</p>', a="48",
         slide="Find 10 less. 10 less than 58 is ___.", strand="Place value", when="last month", calc=False),
    dict(q='<p class="big">47 − 20 =</p>', a="27", slide="47 − 20 = ___", strand="Subtract", when="last week", calc=True),
    dict(q=f'Count in 10s.<p class="frame">43, 53, {BOX}</p>', a="63", slide="Count in 10s: 43, 53, ___", strand="Count", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will find and draw a vertical line of symmetry on a shape."
