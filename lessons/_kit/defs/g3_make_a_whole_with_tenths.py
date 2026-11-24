"""G3 · Make a whole with tenths.
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
A bond to 10 becomes a bond to 1 whole: 7 + 3 = 10, so 7 tenths + 3 tenths = 1 whole, 0.7 + 0.3 = 1. Pictures are
our own plain drawings (defs/_yb12.py): ten frames with 0.1 counters, a whole square in 10 columns, a 100-bead rack
(each row is 1 tenth) and part-whole models."""
import svg
from lessons import BOX, choices, notes_svg, _gd
from defs._yb12 import tframe, dgrid, beads, pw, bar10, polygon, frame, labeled, row, col

L = dict(
    id="G3_Make_a_whole_with_tenths", warm_h=30, check_h=48,
    tools=["tenframe", "decimalgrid", "rekenrek", "partwhole"],
    grade="Grade 3",
    title="Make a whole with tenths",
    ican="I can find two numbers of tenths that make 1 whole.",
    ccss="3.NF.A.1, 4.NF.C.6",
    wrm="WRM Year 4 · Summer Block 1 · Step 1",
    warm_domains=["Add and subtract", "Shapes", "Money", "Multiply"],
    warm=[
        dict(low=dict(q='<p class="big">62 − 28 =</p>', a="34", slide="62 − 28 = ___"),
             high=dict(q='<p class="big">62 − 28 =</p>', a="34", slide="62 − 28 = ___")),
        dict(low=dict(q=f'How many sides?{polygon(6)}', a="6", slide="How many sides does a hexagon have?"),
             high=dict(q=f'How many sides?{polygon(6)}', a="6", slide="How many sides does a hexagon have?")),
        dict(low=dict(q=f'Find the total.{notes_svg([5, 1, 1])}', a="QR 7", slide="Find the total: QR 5, QR 1, QR 1."),
             high=dict(q=f'Find the total.{notes_svg([5, 1, 1])}', a="QR 7", slide="Find the total: QR 5, QR 1, QR 1.")),
        dict(low=dict(q=f'Write the multiplication.{svg.dot_array(3, 6)}', a="3 × 6 = 18", slide="Write the multiplication."),
             high=dict(q=f'Write the multiplication.{svg.dot_array(3, 6)}', a="3 × 6 = 18", slide="Write the multiplication.")),
    ],
    prereq=[
        dict(q=f'<p class="big">7 + {BOX} = 10</p>',
             a="3", slide="7 + ___ = 10"),
        dict(q=f'<p class="big">80 + {BOX} = 100</p>', a="20", slide="80 + ___ = 100"),
        dict(q=f'How many tenths make 1 whole?<div class="vis">{bar10(0, w=200, h=44)}</div><p class="frame">{BOX} tenths</p>',
             a="10 tenths", slide="How many tenths make 1 whole?"),
    ],
    intro=dict(
        vocab=[("tenth", "0.1: 1 of 10 equal parts of 1 whole"), ("whole", "1: all 10 tenths together"),
               ("number bond", "two parts that make a whole")],
        svg=col(tframe(7, lab="0.1", cell=60, n2=3, lab2="0.1"), svg._svg(330, 46,
                '<text x="165" y="36" font-family="Andika, sans-serif" font-size="32" font-weight="700" text-anchor="middle">0.7 + 0.3 = 1</text>'), gap=4),
        rule="10 tenths make 1 whole. Use the bond to 10: 7 + 3 = 10, so 7 tenths + 3 tenths = 1 whole: 0.7 + 0.3 = 1.",
        stem="___ tenths + ___ tenths = 1 whole, so 0.___ + 0.___ = 1.",
    ),
    ido=[
        dict(wide=True, prompt="How many more to fill the ten frame?",
             svg=labeled([tframe(7, lab="1", cell=58), tframe(7, lab="0.1", cell=58)], gap=50),
             work=frame(f'A: 7 + {BOX} = 10 &nbsp; B: 0.7 + {BOX} = 1'),
             a="A: 7 + 3 = 10. B: 0.7 + 0.3 = 1.",
             notes="SAY: 'Frame A: each counter is 1. 7 + 3 = 10.' Point to frame B: 'Each counter is 1 tenth, 0.1. "
                   "7 tenths. 3 more tenths fill the frame. 10 tenths is 1 whole. 0.7 + 0.3 = 1.' ASK: 'What is the same? What is different?'"),
        dict(wide=True, prompt="The square is 1 whole. Each column is 1 tenth. How much is shaded? How much more fills the whole?",
             svg=dgrid(3, s=150, tenths=True),
             work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'),
             a="Shaded: 3 tenths = 0.3. Not shaded: 7 tenths = 0.7. 0.3 + 0.7 = 1.",
             notes="Count the shaded columns: 3. SAY: '3 tenths, 0.3.' Count the white columns: 7. '7 tenths, 0.7.' "
                   "'3 tenths and 7 tenths make 10 tenths. 10 tenths is 1 whole.'"),
    ],
    wedo=[
        dict(wide=True, prompt="There are 100 beads. Each row is 1 tenth. How many tenths are on the left? On the right?",
             svg=beads(3, r=7), work=frame(f'{BOX} tenths + {BOX} tenths = 1 whole'),
             a="3 tenths + 7 tenths = 1 whole (0.3 + 0.7 = 1)",
             notes="ASK: 'How many rows are pushed to the left?' (3.) 'Each row is 1 tenth.' Partners count the rows on the right (7). "
                   "Both say: '3 tenths and 7 tenths make 1 whole.'"),
        dict(prompt="Tiny says, “0.6 + 0.4 = 0.10.” Is Tiny correct?",
             svg=tframe(6, lab="0.1", cell=44, n2=4, lab2="0.1"),
             work=choices(["Yes", "No"]) + frame(f'0.6 + 0.4 = {BOX}'),
             a="No. 6 tenths + 4 tenths = 10 tenths = 1 whole. 0.6 + 0.4 = 1.",
             notes="ASK: 'How many tenths are in the frame?' (10.) 'What do 10 tenths make?' (1 whole.) "
                   "SAY: 'Tiny wrote 0.10. That is not 1. 0.6 + 0.4 = 1.'"),
        dict(wide=True, prompt="Complete. Find 2 ways.", svg=pw("1", ["?", "0.1", "?"], r=38, gap=16, fs=24),
             work=frame(f'{BOX} + 0.1 + {BOX} = 1 &nbsp;&nbsp; {BOX} + 0.1 + {BOX} = 1'),
             a="Any two tenths that make 0.9, e.g. 0.4 + 0.1 + 0.5 = 1, 0.2 + 0.1 + 0.7 = 1.",
             notes="SAY: 'The whole is 10 tenths. 1 tenth is used. 9 tenths are left to share.' Partners find two ways: "
                   "4 and 5, 2 and 7, 3 and 6 … ASK: 'How do you know it makes 1?'"),
        dict(prompt="Write the decimal for each part.", svg=dgrid(2, s=150, tenths=True),
             work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'),
             a="Shaded 0.2. Not shaded 0.8.",
             notes="Partners count the shaded columns (2) and the white columns (8). ASK: '2 tenths and 8 tenths make…?' (1 whole.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=tframe(8, lab="0.1", cell=46), work=frame(f'0.8 + {BOX} = 1'), a="0.2"),
        dict(stars=1, prompt="Write the decimal for each part.", svg=dgrid(4, s=110, tenths=True),
             work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'), a="0.4 and 0.6"),
        dict(stars=1, prompt="Complete.", work=frame(f'0.5 + {BOX} = 1') + frame(f'0.9 + {BOX} = 1'), a="0.5 · 0.1"),
        dict(stars=2, prompt="Complete.", work=frame(f'{BOX} + 0.4 = 1') + frame(f'{BOX} + 0.1 = 1'), a="0.6 · 0.9"),
        dict(stars=2, wide=True, prompt="Complete the fractions.", work=frame(f'3/10 + {BOX}/10 = 1 &nbsp;&nbsp; {BOX}/10 + 6/10 = 1'), a="7/10 · 4/10"),
        dict(stars=2, prompt="Circle the 2 bonds that make 1 whole.",
             work=choices(["0.3 + 0.7", "0.4 + 0.5", "0.8 + 0.2", "0.6 + 0.6"]), a="0.3 + 0.7 and 0.8 + 0.2"),
        dict(stars=3, prompt="Mo thinks of a number. Mo adds 0.3. The answer is 1. What is Mo's number?",
             work=frame(f'{BOX} + 0.3 = 1'), a="0.7"),
        dict(stars=3, prompt="Complete.", svg=pw("1", ["0.2", "0.2", "?"], r=36, gap=14, fs=22), work=frame(f'0.2 + 0.2 + {BOX} = 1'), a="0.6"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=dgrid(2, s=150, tenths=True),
             work=frame(f'0.2 + {BOX} = 1 &nbsp; {BOX}/10 + {BOX}/10 = 1'),
             a="0.8 · 2/10 + 8/10 = 1"),
        dict(wide=True, prompt="Tiny says, “0.9 + 0.1 = 0.10.” Is Tiny correct?",
             calc=False, work=choices(["Yes", "No"]) + frame(f'0.9 + 0.1 = {BOX}'), a="No. 10 tenths = 1 whole. 0.9 + 0.1 = 1."),
    ],
)

# ---------- Guide D (Y4 Sum B1 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 1 · Make a whole with tenths"
L["guide_url"] = "https://drive.google.com/file/d/127EaaS26xYmfWzj0wkb40AAA0loZI3Uj/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>10 tenths make 1 whole, so two numbers of tenths that make 10 tenths are a bond to 1: “___ tenths + ___ tenths = 1 whole, so 0.___ + 0.___ = 1.”</p>
<div class="dnm"><b>Do not miss:</b> 1 whole = 10 tenths. The bond to 10 gives the bond to 1: 7 + 3 = 10, so 0.7 + 0.3 = 1, never 0.10.</div>
<h4>Key model</h4><p>A ten frame with 0.1 counters and a whole square in 10 columns: shade, then fill the rest to 1.</p>
<h4>Avoid</h4><p>Hundredths (next step). Reading 0.7 as “point seven”: say “7 tenths”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, shapes, money, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bond to 10: 7 + 3 = 10.</li><li>Bond to 100: 80 + 20 = 100.</li><li>10 tenths make 1 whole.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not fluent, tenths bonds will not work. Do the ten frame (7 ones, how many more?) first, then swap the ones for 0.1 counters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 0.1: 1 of 10 equal parts of 1 whole</li><li><b>whole</b> = 1: all 10 tenths together</li><li><b>number bond</b> = two parts that make a whole</li></ul>
<h4>Teacher words</h4><ul><li>“How many tenths make 1 whole?”</li><li>“How many more tenths do we need to make 1?”</li><li>“What is the bond to 10? So what is the bond to 1?”</li></ul>
<h4>Routine</h4><p>Shade or count the tenths, say the bond to 10, say it in tenths, write the decimal bond.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Ten frame of ones, then of tenths: 7 + 3 = 10, 0.7 + 0.3 = 1.</li><li>Whole square in 10 columns: shaded and not shaded.</li></ol>
<h4>Watch for</h4><ul><li><b>0.7 + 0.3 = 0.10:</b> “10 tenths is 1 whole, not 0.10.”</li><li><b>Says “tens” for tenths:</b> “Say tenths: 7 tenths.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the bond to 10, partner B says it in tenths; swap.</p>
<h4>Watch for</h4><ul><li><b>Counts beads one by one:</b> “Each row is 1 tenth. Count the rows.”</li><li><b>Tiny (0.6 + 0.4 = 0.10):</b> “Fill the ten frame: 10 tenths = 1.”</li></ul>
<h4>If stuck</h4><p>Say the bond to 10 first (6 + 4 = 10), then read it as tenths.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Ten frames with 0.1 counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 10 tenths = 1 whole, find the missing tenths with the ten frame or the square. Leave the ★★★ problems until the bonds with pictures are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0.2 + 0.8 = 1; 2/10 + 8/10 = 1. Shows: a tenths bond as a decimal and a fraction.</li><li>0.9 + 0.1 = 1, not 0.10. Shows: 10 tenths = 1 whole.</li></ul>
<h4>Show call</h4><p>Show a whole square with 4 tenths shaded. “How many more tenths make 1? Write it two ways.” (0.6, 6/10.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ tenths + ___ tenths = 1 whole.” “10 tenths make 1 whole.”</p><h4>Support</h4><p>Ten frames with 0.1 counters, a whole square in 10 columns and a 100-bead rack.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have play QR notes, a hexagon shape and counters ready.")
L["learn_guide"] = _gd(intro="In this part we learn that 10 tenths make 1 whole.",
    point="The bond to 10 shows the bond to 1: 7 counters and 3 counters fill a ten frame, so 7 tenths and 3 tenths fill 1 whole.",
    ell="Pre-teach 3 words: tenth, whole, number bond. Say “tenths” clearly, not “tens”.",
    student="“7 tenths + 3 tenths = 1 whole, so 0.7 + 0.3 = 1.” Rehearse: choral, partner, alone.",
    tier2="Fill a real ten frame with 0.1 counters. Count the tenths to 10: “1 whole”.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the bond to 10.",
        steps=["Count the counters: 7.", "Count the empty squares: 3.", "Write 3."],
        tools=[{"k": "tenframe", "count": 7}],
        point="A bond to 10 fills the ten frame.", say="“7 and how many make 10?”",
        ell="Frame: “7 and ___ make 10.”", tier2="Fill the empty squares with real counters.",
        watch="Writing 17 or 4. Response: “Count the empty squares.”",
        stuck="Gate: if bonds to 10 are not fluent, practice them on the ten frame first."),
    _gd(intro="In this problem we find the bond to 100.",
        steps=["Think of the bond to 10: 8 + 2 = 10.", "So 80 + 20 = 100.", "Write 20."],
        tools=[{"k": "hundred", "shade": list(range(1, 81))}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [80, "?"], "answer": 20}],
        point="8 tens + 2 tens = 10 tens = 100.", say="“8 and 2 make 10, so 80 and 20 make 100.”",
        ell="Frame: “80 and ___ make 100.”", tier2="Count on in tens from 80 to 100.",
        watch="Writing 2. Response: “8 tens and 2 tens. 2 tens is 20.”"),
    _gd(intro="In this problem we count the tenths in 1 whole.",
        steps=["The bar is 1 whole.", "Count the equal parts: 10.", "Write 10 tenths."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 0, "bars": 1, "labelParts": True}],
        point="10 tenths make 1 whole.", say="“How many equal parts in 1 whole?”",
        ell="Chorus: “10 tenths make 1 whole.”", tier2="Touch and count each part.",
        watch="Writing 1. Response: “Count the parts, not the bars.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we fill 2 ten frames. One has ones. One has tenths.",
        steps=["Frame A: 7 ones. 3 more make 10.", "Frame B: 7 tenths. 3 more tenths fill it.", "10 tenths is 1 whole.", "Write 0.7 + 0.3 = 1."],
        tools=[{"k": "tenframe", "count": 7}, {"k": "decimalgrid", "grid": 10, "shaded": 7}],
        point="Same bond, different value: 7 + 3 = 10, so 0.7 + 0.3 = 1, because 10 tenths fill 1 whole.",
        say="“What is the same? The digits 7 and 3. What is different? Ones or tenths.”",
        student="“7 tenths + 3 tenths = 1 whole.”",
        ell="Point to one counter: “1”, then a tenth counter: “1 tenth”.", tier2="Swap real counters labeled 1 for counters labeled 0.1.",
        watch="Writing 0.7 + 0.3 = 0.10. Response: “The frame is full. 10 tenths is 1 whole.”"),
    _gd(intro="In this problem we find the tenths shaded and not shaded.",
        steps=["The square is 1 whole.", "Count the shaded columns: 3 tenths, 0.3.", "Count the white columns: 7 tenths, 0.7.", "0.3 + 0.7 = 1."],
        tools=[{"k": "decimalgrid", "grid": 10, "shaded": 3}],
        point="Each column is 1 tenth; shaded and not shaded make 1 whole.",
        say="“3 tenths are shaded. How many more tenths fill the whole?”",
        student="“3 tenths + 7 tenths = 1 whole.”",
        ell="Frame: “___ tenths are shaded.”", tier2="Count the columns with a finger.",
        watch="Counting 30 small squares. Response: “Each column is 1 tenth. Count the columns.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we use a bead rack. Each row is 1 tenth.",
        steps=["Count the rows on the left: 3.", "Count the rows on the right: 7.", "3 tenths + 7 tenths = 10 tenths.", "Write 0.3 + 0.7 = 1."],
        tools=[{"k": "rekenrek", "beads": 100, "show": 30}, {"k": "decimalgrid", "grid": 10, "shaded": 3}],
        point="100 beads are 1 whole, so each row of 10 is 1 tenth.",
        say="“How many rows on the left? Each row is 1 tenth.”",
        student="“3 tenths and 7 tenths make 1 whole.”",
        ell="Partners count the rows aloud.", tier2="Cover the right side; count the left rows, then uncover.",
        watch="Counting 30 beads and writing 0.30 or 30. Response: “Count rows. Each row is 1 tenth.”"),
    _gd(intro="In this problem we check Tiny. Tiny says 0.6 + 0.4 = 0.10.",
        steps=["Count the tenths in the frame: 10.", "10 tenths is 1 whole.", "Circle No. Write 0.6 + 0.4 = 1."],
        tools=[{"k": "tenframe", "count": 10}, {"k": "decimalgrid", "grid": 10, "shaded": 6, "shaded2": 4}],
        point="10 tenths is 1 whole, not 0.10.",
        say="“The frame is full. What is 10 tenths?”", student="“Tiny is not correct. 0.6 + 0.4 = 1.”",
        ell="Thumbs up or down, then the frame: “Tiny is not correct because ___.”", tier2="Fill a real ten frame with 0.1 counters.",
        watch="Agreeing with Tiny. Response: “Is the frame full? 10 tenths is 1 whole.”"),
    _gd(intro="In this problem we make 1 whole with 3 parts.",
        steps=["1 whole is 10 tenths.", "0.1 is 1 tenth. 9 tenths are left.", "Split 9 into 2 parts: 4 and 5.", "Write 0.4 + 0.1 + 0.5 = 1."],
        tools=[{"k": "partwhole", "whole": 1, "parts": ["?", 0.1, "?"]}, {"k": "tenframe", "count": 1}],
        point="Many bonds make 1: the parts must total 10 tenths.",
        say="“1 tenth is used. How many tenths are left?”", student="“0.4 + 0.1 + 0.5 = 1.”",
        ell="Frame: “___ tenths and 1 tenth and ___ tenths make 1 whole.”", tier2="Use 10 counters: put 1 aside, split the 9.",
        watch="Parts that make 0.9 in all (forgetting the 0.1). Response: “Add all 3 parts. Is it 10 tenths?”"),
    _gd(intro="In this problem we write the decimal for each part.",
        steps=["Count the shaded columns: 2. Write 0.2.", "Count the white columns: 8. Write 0.8.", "Check: 0.2 + 0.8 = 1."],
        tools=[{"k": "decimalgrid", "grid": 10, "shaded": 2}],
        point="Two parts of tenths that fill the square make 1.",
        say="“2 tenths and 8 tenths make…?”", student="“0.2 + 0.8 = 1.”",
        ell="Frame: “___ tenths are shaded. ___ tenths are white.”", tier2="Count each column aloud.",
        watch="Writing 2 and 8. Response: “They are tenths. Write 0.2 and 0.8.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we fill the ten frame to 1 whole.",
        steps=["Count the 0.1 counters: 8 tenths.", "Count the empty squares: 2.", "Write 0.2."],
        tools=[{"k": "tenframe", "count": 8}],
        point="8 + 2 = 10, so 0.8 + 0.2 = 1.",
        tell="“Count the empty squares. Each one is 1 tenth.”", ell="Frame: “8 tenths and ___ tenths make 1.”",
        tier2="Fill the frame with real counters.", watch="Writing 2. Response: “2 tenths. Write 0.2.”"),
    _gd(intro="In this problem we write the decimal for each part.",
        steps=["Count the shaded columns: 4. Write 0.4.", "Count the white columns: 6. Write 0.6."],
        tools=[{"k": "decimalgrid", "grid": 10, "shaded": 4}],
        point="Shaded and not shaded make 1 whole.",
        tell="“Each column is 1 tenth.”", ell="Frame: “___ tenths are shaded.”",
        tier2="Touch and count each column.", watch="Writing 4 and 6. Response: “Write tenths: 0.4 and 0.6.”"),
    _gd(intro="In this problem we find the missing tenths.",
        steps=["Say the bond to 10: 5 + 5 = 10.", "Write 0.5.", "Say 9 + 1 = 10. Write 0.1."],
        tools=[{"k": "tenframe", "count": 5}, {"k": "tenframe", "count": 9}],
        point="Use the bond to 10 for the bond to 1.",
        tell="“Think of the bond to 10 first.”", ell="Frame: “5 and ___ make 10.”",
        tier2="Use a ten frame for each one.", watch="Writing 0.10 for 0.9 + ? Response: “9 tenths and 1 tenth: write 0.1.”"),
    _gd(intro="In this problem the first part is missing.",
        steps=["Say the bond: ? + 4 = 10, so 6.", "Write 0.6.", "Say ? + 1 = 10, so 9. Write 0.9."],
        tools=[{"k": "partwhole", "whole": 1, "parts": ["?", 0.4]}, {"k": "tenframe", "count": 4}],
        point="★★ A missing first part: the same bond to 10.",
        tell="“The missing part can come first.”", ell="Frame: “___ tenths and 4 tenths make 1.”",
        tier2="Fill a ten frame from 4 to 10.", watch="Writing 1.4. Response: “Do the parts make 1, or more?”"),
    _gd(intro="In this problem we make 1 whole with fractions.",
        steps=["1 whole is 10/10.", "3 tenths + 7 tenths = 10 tenths. Write 7.", "4 tenths + 6 tenths = 10 tenths. Write 4."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 6}],
        point="★★ The same bond as fractions: 3/10 + 7/10 = 1.",
        tell="“1 whole is 10/10.”", ell="Frame: “___ tenths and ___ tenths make 10 tenths.”",
        tier2="Color a strip of 10.", watch="Writing 7/20. Response: “The denominator stays 10.”"),
    _gd(intro="In this problem we find the bonds that make 1 whole.",
        steps=["Read each pair as tenths.", "Does it make 10 tenths?", "Circle 0.3 + 0.7 and 0.8 + 0.2."],
        tools=[{"k": "decimalgrid", "grid": 10, "shaded": 3, "shaded2": 7}],
        point="★★ Check each bond: do the tenths make 10?",
        tell="“0.6 + 0.6 is more than 1.”", ell="Forced choice per pair: “1 whole or not?”",
        tier2="Build each pair on a ten frame.", watch="Circling 0.4 + 0.5. Response: “4 and 5 make 9, not 10.”"),
    _gd(intro="In this problem we find Mo's number.",
        steps=["Mo's number + 0.3 = 1.", "3 + 7 = 10.", "Mo's number is 0.7."],
        tools=[{"k": "partwhole", "whole": 1, "parts": ["?", 0.3]}, {"k": "tenframe", "count": 3}],
        point="★★★ A missing number problem: use the bond to 1.",
        tell="“Write a number sentence first.”", ell="Frame: “Mo's number is ___ because ___.”",
        tier2="Use a ten frame: 3 counters, how many more?", watch="Writing 1.3. Response: “Mo adds to get 1. Is 1.3 less than 1?”",
        reveals="Links a story to a tenths bond."),
    _gd(intro="In this problem we make 1 whole with 3 parts.",
        steps=["0.2 + 0.2 = 0.4: 4 tenths.", "4 + 6 = 10.", "Write 0.6."],
        tools=[{"k": "partwhole", "whole": 1, "parts": [0.2, 0.2, "?"]}, {"k": "decimalgrid", "grid": 10, "shaded": 4}],
        point="★★★ Add the parts we know, then find the bond to 1.",
        tell="“Add the two 0.2 first.”", ell="Frame: “2 tenths and 2 tenths make ___ tenths.”",
        tier2="Shade 2 columns, then 2 more, then count the rest.", watch="Writing 0.8. Response: “There are two 0.2 parts. Add both.”",
        reveals="Partitions 1 into 3 parts."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a bond to 1 two ways.",
        steps=["Count the shaded columns: 0.2.", "The white columns: 0.8.", "Write 2/10 + 8/10 = 1."],
        tools=[{"k": "decimalgrid", "grid": 10, "shaded": 2}],
        point="A tenths bond as a decimal and as a fraction.", ell="Read the prompt aloud.",
        tier2="Allow counting the columns.", watch="Writing 0.8/10. Response: “The fraction is 8/10.”",
        reveals="Tenths bonds as a decimal and a fraction."),
    _gd(intro="In this problem we check Tiny. Tiny says 0.9 + 0.1 = 0.10.",
        steps=["9 tenths + 1 tenth = 10 tenths.", "10 tenths is 1 whole.", "Circle No. Write 1."],
        tools=[{"k": "tenframe", "count": 10}],
        point="10 tenths = 1 whole, not 0.10.", ell="Frame: “Tiny is not correct because ___.”",
        tier2="Allow a ten frame.", watch="Circling Yes. Response: “Fill the ten frame. What do 10 tenths make?”",
        reveals="Students who agree with Tiny need the ten frame again tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">62 − 28 =</p>', a="34", slide="62 − 28 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Count the sides.<div class="vis">{polygon(6, r=58)}</div><p class="frame">{BOX} sides</p>', a="6 sides (a hexagon)",
         slide="Count the sides of the shape. ___ sides", strand="Geometry", when="last term", calc=False),
    dict(q=f'Find the total.<div class="vis">{notes_svg([5, 1, 1], w=96, h=52)}</div><p class="frame">QR {BOX}</p>', a="QR 7",
         slide="Find the total: QR 5, QR 1, QR 1. QR ___", strand="Money", when="last month", calc=False),
    dict(q=f'Write the multiplication for the array.<div class="vis">{svg.dot_array(3, 6, r=12, gap=32)}</div><p class="frame">{BOX} × {BOX} = 18</p>',
         a="3 × 6 = 18 (or 6 × 3 = 18)", slide="Write the multiplication for the array: ___ × ___ = 18", strand="Multiply", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find 2 numbers of tenths that make 1 whole. 10 tenths make 1 whole."
