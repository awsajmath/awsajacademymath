"""G1 · Lines of symmetry on shapes (vertical lines only, as in WRM).
Sources: WRM Y2 Autumn Block 3 Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Shapes are redrawn as clean svg with a red dashed line where a line is
shown; half shapes to complete sit on squared grids."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd as _gd0
from defs._g1_shapes import (pic, pics, paper, frame, GAP, GAPS, RED, INK, FILLS,
                             SQUARE, TRI, PENT, HEX, RECT, HOUSE, RIGHT_TRI, ISO, TALL_RECT, DIAMOND, TRAP, HOUSE_R, CROSS,
                             KITE, PARA)


class _G(str):
    pass


def _gd(**k):
    """lessons._gd that keeps its fields (so the support card can be added later in this def)."""
    s = _G(_gd0(**k))
    s.kw = dict(k)
    return s


gd = _gd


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
        dict(q=f'Circle the word. Is this line vertical or horizontal? <div class="vis">{vertical_line()}</div>{choices(["vertical", "horizontal"])}', a="vertical", slide="Is this line vertical or horizontal?"),
        dict(q=f'Are the two halves the same? Circle Yes or No. <div class="vis">{two_halves()}</div>{yes_no()}', a="Yes (one is a mirror of the other)", slide="Are the two halves the same?"),
        dict(q=f'Circle the name of this shape. <div class="vis">{pic(RECT, 100, "blue", write=False)}</div>{choices(["rectangle", "circle"])}', a="rectangle", slide="What is this shape called? rectangle or circle?"),
    ],
    intro=dict(
        vocab=[("symmetrical", "the same on both sides"), ("vertical", "straight up and down"), ("line of symmetry", "the fold line where the halves match")],
        svg=pic(HOUSE, 120, "orange", vline=1, write=False),
        rule="Draw a line straight up and down, in the middle. Fold on the line: do both halves match?",
        stem="This shape is symmetrical because both sides are the same.",
    ),
    ido=[
        dict(prompt="Fold on the line. Do both halves match? Circle Yes or No.", svg=pic("oval", 150, "blue", vline=0, write=False),
             work=yes_no() + frame(f'Both sides are the {GAP}'), a="Yes. It is symmetrical because both sides are the same.",
             notes="Hold up a paper oval with a vertical line. SAY: 'Vertical means straight up and down.' Fold on the line. ASK: 'Do the halves land on top of each other?' (Yes.) SAY: 'This shape is symmetrical because both sides are the same.' Students repeat."),
        dict(prompt="Find the shapes with a vertical line of symmetry. Color the box.",
             svg=pics([dict(p=RIGHT_TRI, fill="blue"), dict(p=CROSS, fill="orange"), dict(p=ISO, fill="green")], size=100, per=3, box="side", gap=40),
             a="B and C (the cross and the triangle). A has no vertical line of symmetry.",
             notes="Fold each paper shape on a vertical line. The right-angled triangle: the halves do not match. The cross and the triangle: they match. ASK: 'What happens if you turn A around?' (It still has no vertical line of symmetry.)"),
    ],
    wedo=[
        dict(prompt="Faisal drew this line. Is it a line of symmetry? Circle Yes or No.", svg=pic(PARA, 175, "green", vline=1.3, write=False),
             work=yes_no(), a="No. The two sides are not the same.",
             notes="SAY: 'Faisal says: I started in the middle, so it is right.' ASK: 'Fold on the line. Do the halves match?' (No: the slanted sides lean the same way, so the halves do not land on top of each other.) SAY: 'A middle line is not always a line of symmetry. Fold to check.'"),
        dict(prompt="Draw the vertical line of symmetry.", svg=wsvg(svg.side_by_side(pic(HOUSE, 120, "pink", write=False), pic(DIAMOND, 120, "yellow", write=False), gap=50)),
             a="a line straight down the middle of each shape, from the top vertex to the bottom",
             notes="ASK: 'Where is the middle? Put your finger on the top vertex.' Draw with a ruler, straight up and down, from top to bottom. ASK: 'Is it vertical? Is it in the middle? Fold: do the halves match?'"),
        dict(prompt="Dana and Mo drew these lines. Are both right? Circle Yes or No.",
             svg=svg.side_by_side(paper(6, 6, 26, draw=[dict(p=[(3, 0.5), (5.5, 3), (3, 5.5), (0.5, 3)], fill="yellow")], vline=3, write=False),
                                  paper(6, 6, 26, draw=[dict(p=[(1, 1), (5, 1), (5, 5), (1, 5)], fill="blue")], vline=3, write=False), gap=30),
             work=yes_no(), a="Yes. Both lines are vertical and both sides are equal.",
             notes="ASK: 'Each child drew a shape with 4 sides and a vertical line of symmetry. Are they both correct?' Count squares on each side of the line: the same. SAY: 'Both sides are equal, so both are correct.'"),
        dict(prompt="Rashid says this picture is symmetrical. Is Rashid right? Circle Yes or No.",
             svg=pic(PENT, 210, "grey", dots=[(-0.38, -0.05, RED), (0.38, -0.05, "#f2c418"), (-0.3, 0.45, "#f2c418"), (0.3, 0.45, RED)], vline=0, write=False),
             work=yes_no() + frame(f'The dots do not {GAPS}'), a="No. The pentagon shape is symmetrical, but the dots do not match, so the picture is not.",
             notes="SAY: 'Rashid knows a pentagon is symmetrical.' ASK: 'Fold on the line. Does red land on red?' (No, red lands on yellow.) SAY: 'The outline matches, but the picture does not.' ASK: 'How could we make it symmetrical?' (Swap two dots.)"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Find the shapes with a vertical line of symmetry. Color the box.",
             svg=pics([(RECT, "yellow"), ("circle", "blue"), (RIGHT_TRI, "pink"), (SQUARE, "green"), (ISO, "purple"), (HOUSE_R, "orange")], size=120, per=6, box="side"),
             a="A, B, D and E. C and F have no vertical line of symmetry."),
        dict(stars=1, prompt="Draw the vertical line of symmetry.", svg=wsvg(svg.side_by_side(pic(TRAP, 120, "blue", write=False), pic(KITE, 120, "green", write=False), gap=50)),
             a="a vertical line down the middle of each shape"),
        dict(stars=1, prompt="Draw the vertical line of symmetry.", svg=wsvg(svg.side_by_side(pic(HEX, 120, "pink", write=False), pic(PENT, 120, "yellow", write=False), gap=50)),
             a="a vertical line down the middle of each shape"),
        dict(stars=2, wide=True, prompt="Joud drew these lines. Find the correct ones. Color the box.",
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
        dict(wide=True, prompt="Does this triangle have a vertical line of symmetry? Circle Yes or No.", svg=pic(RIGHT_TRI, 130, "green"),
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
    "I Do": """<h4>Teaching route</h4><ol><li>Fix vertical (up and down) versus horizontal.</li><li>Butterflies: the same on both sides = symmetrical.</li><li>Fold a cut-out shape on the line to test it.</li><li>Look at shapes with the line drawn: does it split into a mirror match?</li><li>Draw the vertical line yourself, exactly in the middle.</li><li>Reason: is the line correct (Faisal)? Can looks fool us (Rashid)?</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A folds or holds the mirror, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>“Middle line = symmetrical” (Faisal):</b> “Fold on it: do the halves match?”</li><li><b>“It looks the same” (Rashid):</b> “Fold it: is everything on top a match?” The dots do not match.</li><li><b>Line not vertical:</b> “Is it straight up and down? Today only vertical counts.”</li></ul>""",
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
    _gd(intro="In this problem we check Faisal's line.", point="A line in the middle is not always a line of symmetry.", say="“Fold on Faisal's line. Do the halves match?”", student="“Faisal is wrong. Both sides are not the same.”",
        ell="Frame: “The two sides are not the same.”", tier2="Cut out the shape and fold on Faisal's line.",
        watch="Agreeing because the line is in the middle. Response: “Middle is not enough. The halves must match.”", reveals="Whether students test by folding."),
    _gd(intro="In this problem we draw a vertical line of symmetry.", point="Draw the line from the top vertex straight down the middle.", steps="1. Find the top middle. 2. Ruler straight down. 3. Fold to check.", say="“Is it vertical? Is it in the middle?”",
        ell="Students say “up and down, in the middle” as they draw.", tier2="Mark the top and bottom middle points with dots first, then join with a ruler.",
        watch="A line off to one side. Response: “Count the space on each side. Is it the same?”"),
    _gd(intro="In this problem we check the lines Dana and Mo drew.", point="Different shapes can both have a vertical line of symmetry; count the squares on each side.", say="“Are both children correct? How do you know?”", student="“Both sides are equal, so both are correct.”",
        ell="Frame: “Both sides have ___ squares.”", tier2="Count the squares to the left and right of the line.",
        watch="Thinking the diamond is wrong because it is tilted. Response: “Count each side. Equal?”"),
    _gd(intro="In this problem we check if Rashid is right.", point="The outline can be symmetrical but the picture not: the dots must match too.", say="“Fold on the line. Does red land on red?”", student="“It is not symmetrical because the dots do not match.”",
        ell="Teach “match”: the same color in the same place.", tier2="Use a mirror on the line and look at the dots.",
        watch="“It is a pentagon so it is symmetrical” (Rashid). Response: “Check everything, not only the outline.”", reveals="Checks the whole image, not only the outline."),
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
    _gd(intro="In this problem we check the lines Joud drew.", point="★★ Check Joud's lines: vertical, in the middle, and the halves match.", steps="1. Is the line vertical? 2. Is it in the middle? 3. Do the halves match? 4. Color the box only if all three are yes.", tell="“Look out for lines that are not in the middle.”",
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
    dict(q=f'Find 10 less.<div class="vis">{svg.base10(4, 0)}</div><p class="frame">10 less than 40 is {BOX}</p>', a="30",
         slide="Find 10 less. 10 less than 40 is ___.", strand="Place value", when="last month", calc=False),
    dict(q='<p class="big">60 − 20 =</p>', a="40", slide="60 − 20 = ___", strand="Subtract", when="last week", calc=True),
    dict(q=f'Count in 10s.<p class="frame">43, 53, {BOX}</p>', a="63", slide="Count in 10s: 43, 53, ___", strand="Count", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will find and draw a vertical line of symmetry on a shape."

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)



def add_support_tools(L, sups):
    """sups: {sec: [(support, tools), ...]}: the support card and the problem's own pre-loaded tools."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (sp, tl) in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            kw["support"] = sp
            kw["tools"] = tl
            p["guide"] = gd(**kw)


SH = lambda *n: {"k": "shapes2d", "shapes": list(n), "show": ["symmetry"]}
GR = {"k": "grid", "cols": 6, "rows": 6}


def FOLD(names, ans):
    return SUP([f"Give paper cut-outs: {', '.join(names)}.", "Fold each one straight up and down, in the middle.", f"Halves land on top of each other? {ans}"],
               ["Draw a dashed line straight down the middle of the picture.", "Check: is each side the same, like a mirror?"],
               "“Fold it. If the halves match, the fold line is a line of symmetry.”", [SH(*names)], ideas="Stand a small mirror on the line: the half and its mirror make the whole shape.")


def DRAW(names):
    return SUP([f"Fold paper cut-outs of the {' and the '.join(names)} in half, up and down.", "Open them: the crease is the line of symmetry.", "Lay a ruler on the crease."],
               ["Dot the middle of the top and the middle of the bottom.", "Join the dots with a ruler.", "Count: same space on each side?"],
               "“The line goes straight up and down, exactly in the middle, so the halves match.”", [SH(*names)])


def COMP(sides, name):
    return SUP(["Stand a mirror on the dashed line.", "Look in the mirror: you see the whole shape.", f"Copy each vertex across with counters on squared paper."],
               ["Count the squares from the line to each vertex.", "Dot the same count on the other side.", f"Join the dots. Count: {sides} sides, {sides} vertices."],
               f"“The other half is a mirror: the same distance from the line. It is a {name} with {sides} sides.”", [GR])


add_support_tools(L, {
    "prereq": [
        (SUP(["Stand up tall: arm straight up and down is vertical.", "Arm flat across like the floor is horizontal."], ["Draw a door (vertical edges) and the floor (horizontal)."],
             "“Vertical goes up and down, like a tall building.”", [{"k": "angle", "deg": 90}]), [{"k": "grid", "cols": 4, "rows": 4, "label": "Grid: draw vertical and horizontal lines"}]),
        (SUP(["Cut out the 2 triangles.", "Flip one over and put it on the other.", "They match: the same."], ["Draw a line between the halves.", "Each point is the same distance from the line."],
             "“One half is the mirror of the other.”", [SH("right triangle")]), [SH("right triangle")]),
        (SUP(["Hold a paper rectangle.", "Count the sides: 4, 2 long and 2 short."], ["Mark the long sides one color and the short sides another."],
             "“4 sides, 2 long and 2 short: a rectangle.”", [SH("rectangle", "circle")]), [SH("rectangle", "circle")]),
    ],
    "ido": [(FOLD(["oval"], "Yes."), [SH("oval")]), (FOLD(["right triangle", "isosceles triangle"], "The triangle B side: yes; A: no."), [SH("right triangle", "isosceles triangle"), GR])],
    "wedo": [
        (SUP(["Cut out a parallelogram.", "Fold it on Faisal's line.", "The slanted sides do not land on each other: no."], ["Draw the shape again on the other side of the line as a mirror.", "It does not match the real shape."],
             "“A middle line is not always a line of symmetry. Fold to check.”", [SH("parallelogram")]), [SH("parallelogram")]),
        (DRAW(["house", "rhombus"]), [SH("pentagon", "rhombus")]),
        (SUP(["Copy both shapes on squared paper.", "Count the squares left of the line and right of the line.", "The same on each side: both right."],
             ["Shade the squares on each side of each line.", "Count them: equal."], "“Both sides are equal, so both lines are lines of symmetry.”", [SH("rhombus", "square")]),
         [SH("rhombus", "square"), GR]),
        (SUP(["Draw the pentagon on paper with 2 red and 2 yellow dots.", "Fold on the line.", "Red lands on yellow: no match."], ["Draw an arrow from each dot across the line.", "Check the color it lands on."],
             "“The outline matches, but the dots do not, so the picture is not symmetrical.”", [SH("pentagon")]), [SH("pentagon")]),
    ],
    "youdo": [
        (FOLD(["rectangle", "circle", "right triangle", "square", "isosceles triangle", "pentagon"], "A, B, D, E: yes."),
         [SH("rectangle", "circle", "right triangle", "square", "isosceles triangle", {"name": "pentagon", "rotate": 90})]),
        (DRAW(["trapezoid", "kite"]), [SH("trapezoid", "kite")]),
        (DRAW(["hexagon", "pentagon"]), [SH("hexagon", "pentagon")]),
        (SUP(["Cut out the 6 shapes.", "Fold each one on Joud's line.", "Halves match: correct (A, B, E)."], ["Measure each side of each line with a ruler.", "Same both sides AND the halves match: correct."],
             "“A correct line is vertical, in the middle, and the halves match.”", [SH("rectangle", "isosceles triangle", "pentagon", "circle", "trapezoid", "right triangle")]),
         [SH("rectangle", "isosceles triangle", "pentagon", "circle", "trapezoid", "right triangle")]),
        (COMP(3, "triangle"), [GR, SH("isosceles triangle")]),
        (COMP(5, "pentagon"), [GR, SH("pentagon")]),
        (COMP(8, "T shape"), [GR]),
        (SUP(["Put a hexagon pattern block on the line, its middle on the line.", "Trace around it.", "Fold: the halves match."], ["Draw 3 sides on one side of the line, from the top of the line to the bottom.", "Mirror them on the other side.", "Count: 6 sides."],
             "“Draw half, then mirror it. Both halves are the same, so the line is a line of symmetry.”", [{"k": "patternblocks", "pieces": ["hexagon"]}]), [GR, SH("hexagon")]),
    ],
    "exit": [(DRAW(["rectangle", "triangle"]), [SH("rectangle", "isosceles triangle")]),
             (FOLD(["right triangle"], "No: the halves do not match."), [SH("right triangle")])],
})
L["warm4_guides"] = [
    gd(intro="In this box we add 5 and 5.", steps=["Show 5 fingers on each hand.", "5 + 5 = 10."], point="5 and 5 is a double: 2 hands of 5 fingers make 10.",
       ell="Frame: “5 and 5 make 10.”", tier2="Fill a ten frame: 5 red, 5 yellow.", watch="Writing 55. Response: “Add: how many altogether?”",
       tools=[{"k": "tenframe", "count": 10}],
       support=SUP(["Put 5 red and 5 yellow counters on a ten frame.", "The frame is full: 10."], ["Draw 2 rows of 5 dots.", "Count all: 10."], "“2 fives make a full ten frame: 10.”",
                   [{"k": "fingers", "n": 10}])),
    gd(intro="In this box we find 10 less than 40.", steps=["Count the tens: 4 tens.", "Take away 1 ten.", "3 tens: 30."],
       point="10 less is 1 ten fewer, so the tens digit goes down by 1: 40 becomes 30.", ell="Frame: “10 less than 40 is 30.”",
       tier2="Take 1 rod away from 4 rods.", watch="Writing 39. Response: “Take 1 ten, not 1 one.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}],
       support=SUP(["Lay 4 ten rods.", "Take 1 rod away.", "Count in 10s: 10, 20, 30."], ["Cross out 1 ten in the picture.", "Count the tens left: 30."], "“1 ten less: 4 tens become 3 tens.”",
                   [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[40, 30, "−10"]]}])),
    gd(intro="In this box we subtract 20 from 60.", steps=["60 is 6 tens.", "Take away 2 tens.", "4 tens: 40."], point="6 tens take away 2 tens is 4 tens, just like 6 − 2 = 4.",
       ell="Frame: “60 take away 20 is 40.”", tier2="Take 2 rods away from 6 rods.", watch="Writing 58. Response: “20 is 2 tens.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}],
       support=SUP(["Lay 6 ten rods.", "Take away 2 rods.", "Count in 10s: 40."], ["Draw a number line in 10s.", "Jump back 2 tens from 60 to 40."], "“6 tens take away 2 tens is 4 tens.”",
                   [{"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "jumps": [[60, 50, "−10"], [50, 40, "−10"]]}])),
    gd(intro="In this box we count in 10s from 43.", steps=["43, 53: 1 more ten.", "53 and 1 more ten is 63."], point="Each step adds 1 ten, so the tens digit goes up and the ones digit stays 3.",
       ell="Frame: “After 53 comes 63.”", tier2="Point down the 3 column of a 100 square.", watch="Writing 54. Response: “We add a ten, not a one.”",
       tools=[{"k": "hundred", "shade": [43, 53, 63]}],
       support=SUP(["Build 43 with 4 rods and 3 cubes.", "Add 1 rod: 53. Add 1 more rod: 63."], ["On a 100 square, move down 1 row each time: 43, 53, 63."], "“1 more ten each time. The ones stay 3.”",
                   [{"k": "bundles", "tens": 4, "ones": 3}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Lines of symmetry are Grade 4 (4.G.A.3)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 + 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 − 20 with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[53, 63, 73], answer=63, correct_when='Shows 63 (the number cards): 63', tool={'k': 'hundred', 'shade': [43, 53, 63]}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right word.', choices=['vertical', 'horizontal'], answer='vertical', correct_when='Points to or taps vertical: vertical', tool={'k': 'grid', 'cols': 4, 'rows': 4, 'label': 'Grid: draw vertical and horizontal lines'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the two halves the same?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (one is a mirror of the other)', tool={'k': 'shapes2d', 'shapes': ['right triangle'], 'show': ['symmetry']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['rectangle', 'circle'], answer='rectangle', correct_when='Points to or taps rectangle: rectangle', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'circle'], 'show': ['symmetry']}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do both halves match?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. It is symmetrical because both sides are the same.', tool={'k': 'shapes2d', 'shapes': ['oval'], 'show': ['symmetry']}),
        dict(mode='tap', card='word', prompt='Point to the shapes with a vertical line of symmetry.', choices=['A', 'B', 'C'], answers=['B', 'C'], correct_when='Points to B and C (the cross and the triangle). A has no vertical line of symmetry.', tool={'k': 'shapes2d', 'shapes': ['right triangle', 'isosceles triangle'], 'show': ['symmetry']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a line of symmetry?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The two sides are not the same.', tool={'k': 'shapes2d', 'shapes': ['parallelogram'], 'show': ['symmetry']}),
        dict(mode='build', prompt='Fold the shape in half to find the line of symmetry, then run your finger along it.', correct_when='Shows it: a line straight down the middle of each shape, from the top vertex to the bottom', tool={'k': 'shapes2d', 'shapes': ['pentagon', 'rhombus'], 'show': ['symmetry']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are both right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Both lines are vertical and both sides are equal.', tool={'k': 'shapes2d', 'shapes': ['rhombus', 'square'], 'show': ['symmetry']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The pentagon shape is symmetrical, but the dots do not match, so the picture is not.', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['symmetry']}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the shapes with a vertical line of symmetry.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['A', 'B', 'D', 'E'], correct_when='Points to A, B, D and E. C and F have no vertical line of symmetry.', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'circle', 'right triangle', 'square', 'isosceles triangle', {'name': 'pentagon', 'rotate': 90}], 'show': ['symmetry']}),
        dict(mode='build', prompt='Fold the shape in half to find the line of symmetry, then run your finger along it.', correct_when='Shows it: a vertical line down the middle of each shape', tool={'k': 'shapes2d', 'shapes': ['trapezoid', 'kite'], 'show': ['symmetry']}),
        dict(mode='build', prompt='Fold the shape in half to find the line of symmetry, then run your finger along it.', correct_when='Shows it: a vertical line down the middle of each shape', tool={'k': 'shapes2d', 'shapes': ['hexagon', 'pentagon'], 'show': ['symmetry']}),
        dict(mode='tap', card='word', prompt='Point to the right lines.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['A', 'B', 'E'], correct_when='Points to A, B and E. C and D are not in the middle; F has no vertical line of symmetry.', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'isosceles triangle', 'pentagon', 'circle', 'trapezoid', 'right triangle'], 'show': ['symmetry']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ sides and ... vertices.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 sides and ___ vertices.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 3 and 3 (or holds up the cards): a triangle: 3 sides and 3 vertices', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ sides and ... vertices.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 sides and ___ vertices.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 5 and 5 (or holds up the cards): a pentagon: 5 sides and 5 vertices', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ sides and ... vertices.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '8 sides and ___ vertices.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 8 and 8 (or holds up the cards): a T shape: 8 sides and 8 vertices', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='build', prompt='Use squares on the grid to show a shape with 6 sides and this line of symmetry.', correct_when='Builds it: e.g. a hexagon with its middle on the line, the same on both sides', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
    ],
    "exit": [
        dict(mode='build', prompt='Fold the shape in half to find the line of symmetry, then run your finger along it.', correct_when='Shows it: a vertical line down the middle of the rectangle and of the triangle. Both sides are the same.', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'isosceles triangle'], 'show': ['symmetry']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does this triangle have a vertical line of symmetry?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. When I fold it, the two sides do not match.', tool={'k': 'shapes2d', 'shapes': ['right triangle'], 'show': ['symmetry']}),
    ],
})
