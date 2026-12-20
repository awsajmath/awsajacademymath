"""G3 · Make a whole with hundredths.
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub).
A bond to 100 becomes a bond to 1 whole: 65 + 35 = 100, so 0.65 + 0.35 = 1. Pictures are our own plain drawings
(defs/_yb12.py): a hundred grid (1 whole, each column 1 tenth, each small square 1 hundredth), a 100-bead rack (each
bead 1 hundredth) and part-whole models."""
import svg
from lessons import BOX, choices, coins_svg, notes_svg, _gd
from defs._yb12 import dgrid, beads, pw, frame, row, col

L = dict(
    id="G3_Make_a_whole_with_hundredths", warm_h=30, check_h=48,
    tools=["decimalgrid", "rekenrek", "partwhole", "hundred"],
    grade="Grade 3",
    title="Make a whole with hundredths",
    ican="I can find two numbers of hundredths that make 1 whole.",
    ccss="3.NF.A.1, 4.NF.C.6",
    wrm="WRM Year 4 · Summer Block 1 · Step 2",
    warm_domains=["Add and subtract", "Time", "Money", "Divide"],
    warm=[
        dict(low=dict(q='<p class="big">45 + 38 =</p>', a="83", slide="45 + 38 = ___"),
             high=dict(q='<p class="big">45 + 38 =</p>', a="83", slide="45 + 38 = ___")),
        dict(low=dict(q=f'Write the time.{svg.clock(8, 15)}', a="8:15", slide="Write the time."),
             high=dict(q=f'Write the time.{svg.clock(8, 15)}', a="8:15", slide="Write the time.")),
        dict(low=dict(q=f'Find the total.{coins_svg([25, 25, 10, 5], grade="Grade 3")}', a="QR 0.65", slide="Find the total."),
             high=dict(q=f'Find the total.{coins_svg([25, 25, 10, 5], grade="Grade 3")}', a="QR 0.65", slide="Find the total.")),
        dict(low=dict(q=f'Write the division.{svg.dot_array(3, 5)}', a="15 ÷ 3 = 5", slide="Write the division."),
             high=dict(q=f'Write the division.{svg.dot_array(3, 5)}', a="15 ÷ 3 = 5", slide="Write the division.")),
    ],
    prereq=[
        dict(q=f'<p class="big">60 + {BOX} = 100</p>', a="40", slide="60 + ___ = 100"),
        dict(q=f'<p class="big">0.7 + {BOX} = 1</p>', a="0.3", slide="0.7 + ___ = 1"),
        dict(q=f'How many hundredths make 1 whole?<div class="vis">{dgrid(0, s=110)}</div><p class="frame">{BOX} hundredths</p>',
             a="100 hundredths", slide="How many hundredths make 1 whole?"),
    ],
    intro=dict(
        vocab=[("hundredth", "0.01: 1 of 100 equal parts of 1 whole"), ("tenth", "0.1: 10 hundredths"),
               ("whole", "1: all 100 hundredths together")],
        svg=col(dgrid(65, 35, s=170), svg._svg(330, 46,
                '<text x="165" y="36" font-family="Andika, sans-serif" font-size="32" font-weight="700" text-anchor="middle">0.65 + 0.35 = 1</text>'), gap=4),
        rule="100 hundredths make 1 whole. Use the bond to 100: 65 + 35 = 100, so 0.65 + 0.35 = 1.",
        stem="___ hundredths + ___ hundredths = 1 whole, so 0.___ + 0.___ = 1.",
    ),
    ido=[
        dict(wide=True, prompt="The square is 1 whole. How much is shaded? How much more fills the whole?",
             svg=dgrid(91, s=170), work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'),
             a="Shaded 0.91. Not shaded 0.09. 0.91 + 0.09 = 1.",
             notes="SAY: 'The square is 1 whole. 100 small squares. Each one is 1 hundredth.' Count the full columns in tens: "
                   "10, 20 … 90, then 1 more: 91 hundredths, 0.91. ASK: 'How many white squares?' (9.) '9 hundredths: 0.09, "
                   "not 0.9.' SAY: '91 + 9 = 100, so 0.91 + 0.09 = 1.'"),
        dict(wide=True, prompt="How much is shaded? How much more fills the whole?",
             svg=dgrid(23, s=170), work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'),
             a="Shaded 0.23. Not shaded 0.77. 0.23 + 0.77 = 1.",
             notes="Count the full columns: 2 tenths, 20 hundredths, then 3 more: 23 hundredths, 0.23. "
                   "ASK: '23 and how many make 100?' (77.) SAY: '0.23 + 0.77 = 1.'"),
    ],
    wedo=[
        dict(wide=True, prompt="There are 100 beads. Each bead is 1 hundredth. How many hundredths are on the left? On the right?",
             svg=beads(34, r=7, unit="bead"), work=frame(f'{BOX} hundredths + {BOX} hundredths = 1 whole'),
             a="34 hundredths + 66 hundredths = 1 whole (0.34 + 0.66 = 1)",
             notes="ASK: 'How many beads on the left?' Count the full rows in tens: 10, 20, 30, then 31 … 34. "
                   "Partners find the right: 66. Both say: '34 hundredths and 66 hundredths make 1 whole.'"),
        dict(prompt="Complete the part-whole model.", svg=pw("1", ["0.85", "?"], r=50, fs=28),
             work=frame(f'0.85 + {BOX} = 1'), a="0.15",
             notes="ASK: '85 and how many make 100?' (15.) SAY: '85 hundredths and 15 hundredths make 1 whole: 0.85 + 0.15 = 1.'"),
        dict(prompt="Nasser says, “0.6 + 0.94 = 1.” Is Nasser correct?", svg=dgrid(60, s=130),
             work=choices(["Yes", "No"]) + frame(f'0.6 + {BOX} = 1'),
             a="No. 0.6 is 60 hundredths. 60 + 40 = 100, so 0.6 + 0.4 = 1.",
             notes="ASK: 'How many hundredths is 0.6?' Count the columns: 6 tenths = 60 hundredths. "
                   "SAY: 'Nasser used 6 + 94 = 100. But 0.6 is 60 hundredths, not 6. 60 + 40 = 100, so 0.6 + 0.4 = 1.'"),
        dict(prompt="Joud has 1 m of string (100 cm). Joud cuts 36 cm for Khadija. Joud cuts 22 cm for Mo. How much string is left?",
             work=frame(f'{BOX} cm') + frame(f'{BOX} m'),
             a="42 cm = 0.42 m (36 + 22 = 58, 100 − 58 = 42)",
             notes="SAY: '1 m is 100 cm. So 1 cm is 1 hundredth of a meter.' Add the cuts: 36 + 22 = 58. "
                   "'58 and how many make 100?' (42.) '42 cm is 0.42 m.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the decimal for each part.", svg=dgrid(45, s=120),
             work=frame(f'Shaded: {BOX} &nbsp; Not shaded: {BOX}'), a="0.45 and 0.55"),
        dict(stars=1, prompt="Complete.", work=frame(f'75 + {BOX} = 100') + frame(f'0.75 + {BOX} = 1'), a="25 · 0.25"),
        dict(stars=1, prompt="Complete.", work=frame(f'40/100 + <span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">100</span></span> = 1'), a="60"),
        dict(stars=2, prompt="Complete.", work=frame(f'{BOX} + 0.19 = 1') + frame(f'{BOX} + 0.01 = 1'), a="0.81 · 0.99"),
        dict(stars=2, wide=True, prompt="Each bead is 1 hundredth. Complete.", svg=beads(52, r=7, unit="bead"),
             work=frame(f'{BOX} + {BOX} = 1'), a="0.52 + 0.48 = 1"),
        dict(stars=2, prompt="Circle the 2 bonds that make 1 whole.",
             work=choices(["0.4 + 0.6", "0.04 + 0.6", "0.37 + 0.63", "0.5 + 0.05"]), a="0.4 + 0.6 and 0.37 + 0.63"),
        dict(stars=3, prompt="Joud has QR 1. Joud spends QR 0.45. How much money is left?",
             svg=notes_svg([1], w=110, h=58), work=frame(f'QR {BOX}'), a="QR 0.55"),
        dict(stars=3, wide=True, prompt="Complete.", svg=pw("1", ["0.25", "0.25", "?"], r=40, gap=14, fs=22),
             work=frame(f'0.25 + 0.25 + {BOX} = 1'), a="0.5 (or 0.50)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frame(f'0.34 + {BOX} = 1') + frame(f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">100</span></span> + <span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">100</span></span> = 1'),
             a="0.66 · 34/100 + 66/100 = 1"),
        dict(wide=True, prompt="Maha says, “0.8 + 0.92 = 1.” Is Maha correct?", calc=False,
             work=choices(["Yes", "No"]) + frame(f'0.8 + {BOX} = 1'), a="No. 0.8 = 80 hundredths. 0.8 + 0.2 = 1."),
    ],
)

# ---------- Guide D (Y4 Sum B1 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 2 · Make a whole with hundredths"
L["guide_url"] = "https://drive.google.com/file/d/1jbLznxBaSV7y_2IbfCkwwF2ht4yDov6o/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>100 hundredths make 1 whole, so two numbers of hundredths that make 100 hundredths are a bond to 1: “___ hundredths + ___ hundredths = 1 whole, so 0.___ + 0.___ = 1.”</p>
<div class="dnm"><b>Do not miss:</b> 1 whole = 100 hundredths. Do not mix tenths and hundredths: 0.8 is 80 hundredths, so 0.8 + 0.2 = 1, not 0.92.</div>
<h4>Key model</h4><p>A hundred grid: each column is 1 tenth, each small square is 1 hundredth. Shade, then fill the rest to 1.</p>
<h4>Avoid</h4><p>“Point three four”: say “34 hundredths”. Writing 0.9 for 9 hundredths (it is 0.09).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, time, money, divide.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bond to 100: 60 + 40 = 100.</li><li>Bond to 1 in tenths: 0.7 + 0.3 = 1.</li><li>100 hundredths make 1 whole.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 100 are not fluent, practice them on a hundred square first, then read them as hundredths.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>hundredth</b> = 0.01: 1 of 100 equal parts of 1 whole</li><li><b>tenth</b> = 0.1: 10 hundredths</li><li><b>whole</b> = 1: all 100 hundredths together</li></ul>
<h4>Teacher words</h4><ul><li>“How many hundredths make 1 whole?”</li><li>“How many more hundredths do we need to make 1?”</li><li>“Do the hundredths add to 100? Then it makes 1.”</li></ul>
<h4>Routine</h4><p>Count the columns in tens, then the squares; say the bond to 100; say it in hundredths; write the decimal bond.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Grid: 91 hundredths shaded, 9 more: 0.91 + 0.09 = 1.</li><li>Grid: 23 hundredths shaded, 77 more: 0.23 + 0.77 = 1.</li></ol>
<h4>Watch for</h4><ul><li><b>0.9 for 9 hundredths:</b> “9 hundredths is 0.09: no tenths.”</li><li><b>Counts every square one by one:</b> “Count full columns in tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the bond to 100, partner B says it in hundredths; swap.</p>
<h4>Watch for</h4><ul><li><b>Nasser (0.6 + 0.94):</b> “0.6 is 60 hundredths. 60 + 40 = 100.”</li><li><b>String: answers 58:</b> “58 cm is cut. How much is left?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “More to make 1: is it 0.4 or 0.94?” then prove it on the grid.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundred grids on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 100 hundredths = 1 whole, find the missing hundredths on the grid. Leave the ★★★ problems until the grid bonds are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0.34 + 0.66 = 1; 34/100 + 66/100 = 1. Shows: a hundredths bond as a decimal and a fraction.</li><li>Maha: 0.8 + 0.2 = 1, not 0.92. Shows: does not mix tenths and hundredths.</li></ul>
<h4>Show call</h4><p>Show a grid with 57 hundredths shaded. “How many more make 1? How do you know?” (0.43.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ hundredths + ___ hundredths = 1 whole.” “100 hundredths make 1 whole.”</p><h4>Support</h4><p>Hundred grids, a 100-bead rack and a hundred square for bonds to 100.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a clock, play coins (0.25, 0.10, 0.05) and counters ready.")
L["learn_guide"] = _gd(intro="In this part we learn that 100 hundredths make 1 whole.",
    point="The bond to 100 shows the bond to 1: 65 squares and 35 squares fill the grid, so 65 hundredths and 35 hundredths fill 1 whole.",
    ell="Pre-teach 3 words: hundredth, tenth, whole. Say “hundredths” clearly.",
    student="“65 hundredths + 35 hundredths = 1 whole, so 0.65 + 0.35 = 1.” Rehearse: choral, partner, alone.",
    tier2="Shade a real hundred grid. Count the columns in tens, then the squares.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the bond to 100.",
        steps=["Think of the bond to 10: 6 + 4 = 10.", "So 60 + 40 = 100.", "Write 40."],
        tools=[{"k": "hundred", "shade": list(range(1, 61))}],
        point="6 tens + 4 tens = 10 tens = 100.", say="“6 and 4 make 10, so 60 and 40 make 100.”",
        ell="Frame: “60 and ___ make 100.”", tier2="Count on in tens from 60.",
        watch="Writing 4. Response: “4 tens. Write 40.”",
        stuck="Gate: if bonds to 100 are not fluent, practice them on a hundred square first."),
    _gd(intro="In this problem we find the bond to 1 in tenths.",
        steps=["7 + 3 = 10.", "So 7 tenths + 3 tenths = 1 whole.", "Write 0.3."],
        tools=[{"k": "decimalgrid", "grid": 10, "shaded": 7}],
        point="10 tenths make 1 whole.", say="“7 tenths and how many tenths make 1?”",
        ell="Frame: “7 tenths and ___ tenths make 1.”", tier2="Use a ten frame with 0.1 counters.",
        watch="Writing 0.10 or 3. Response: “3 tenths. Write 0.3.”"),
    _gd(intro="In this problem we count the hundredths in 1 whole.",
        steps=["The square is 1 whole.", "Count the columns in tens: 10, 20 … 100.", "Write 100 hundredths."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 0}],
        point="100 hundredths make 1 whole.", say="“How many small squares in 1 whole?”",
        ell="Chorus: “100 hundredths make 1 whole.”", tier2="Count the columns in tens with a finger.",
        watch="Writing 10. Response: “10 columns. How many small squares?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the hundredths shaded and not shaded.",
        steps=["Count the full columns in tens: 90.", "Count on: 91 hundredths, 0.91.", "Count the white squares: 9 hundredths, 0.09.", "91 + 9 = 100, so 0.91 + 0.09 = 1."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 91}],
        point="Each small square is 1 hundredth; the bond to 100 gives the bond to 1.",
        say="“9 hundredths is 0.09: there are no tenths.”",
        student="“91 hundredths + 9 hundredths = 1 whole.”",
        ell="Point to one column: “1 tenth”, one square: “1 hundredth”.", tier2="Cover the shaded part; count the white squares.",
        watch="Writing 0.9 for 9 hundredths. Response: “Is there a full white column? No tenths: 0.09.”"),
    _gd(intro="In this problem we find the hundredths shaded and not shaded.",
        steps=["Count the full columns: 20.", "Count on: 21, 22, 23. Write 0.23.", "23 + 77 = 100. Write 0.77."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 23}, {"k": "hundred", "shade": list(range(1, 24))}],
        point="Use the bond to 100 to find the hundredths that fill the whole.",
        say="“23 and how many make 100?”", student="“0.23 + 0.77 = 1.”",
        ell="Frame: “___ hundredths are shaded.”", tier2="Count on from 23 to 100 on a hundred square: 7 tens and 7 ones.",
        watch="Writing 0.87 (adding the tens to 10 and the ones to 10). Response: “Do 23 and 87 make 100? Check.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we use a bead rack. Each bead is 1 hundredth.",
        steps=["Count the left beads: full rows in tens, then ones: 34.", "34 + 66 = 100.", "Write 34 hundredths + 66 hundredths."],
        tools=[{"k": "rekenrek", "beads": 100, "show": 34}, {"k": "decimalgrid", "grid": 100, "shaded": 34}],
        point="100 beads are 1 whole, so each bead is 1 hundredth.",
        say="“How many beads on the left? How many on the right?”", student="“34 hundredths and 66 hundredths make 1 whole.”",
        ell="Partners count the rows in tens aloud.", tier2="Cover the right side first.",
        watch="Writing 0.34 + 0.76. Response: “Count the right side: do they make 100?”"),
    _gd(intro="In this problem we find the missing part of 1 whole.",
        steps=["The whole is 1: 100 hundredths.", "One part is 0.85: 85 hundredths.", "85 + 15 = 100. Write 0.15."],
        tools=[{"k": "partwhole", "whole": 1, "parts": [0.85, "?"]}, {"k": "decimalgrid", "grid": 100, "shaded": 85}],
        point="The bond to 100 finds the missing hundredths.",
        say="“85 and how many make 100?”", student="“0.85 + 0.15 = 1.”",
        ell="Frame: “85 hundredths and ___ hundredths make 1.”", tier2="Shade 85 on a grid; count the white squares.",
        watch="Writing 0.25 (5 + 5 and 8 + 2). Response: “Count on from 85 to 100: 15.”"),
    _gd(intro="In this problem we check Nasser. Nasser says 0.6 + 0.94 = 1.",
        steps=["0.6 is 6 tenths: 60 hundredths.", "60 + 40 = 100.", "Circle No. Write 0.4."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 60}],
        point="Do not mix tenths and hundredths: 0.6 is 60 hundredths.",
        say="“How many hundredths is 0.6?”", student="“Nasser is not correct. 0.6 + 0.4 = 1.”",
        ell="Frame: “Nasser is not correct because ___.”", tier2="Count the shaded columns in tens.",
        watch="Agreeing with Nasser. Response: “0.6 is 6 columns: 60 squares. How many more make 100?”"),
    _gd(intro="In this problem we find how much string is left.",
        steps=["1 m is 100 cm.", "36 + 22 = 58 cm is cut.", "100 − 58 = 42 cm left.", "42 cm is 0.42 m."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [36, 22, "?"], "answer": 42, "unit": "cm"}, {"k": "decimalgrid", "grid": 100, "shaded": 58}],
        point="1 cm is 1 hundredth of 1 m, so a bond to 100 cm is a bond to 1 m.",
        say="“How much is cut? How much is left?”", student="“42 cm is left. That is 0.42 m.”",
        ell="Act it out with a meter stick.", tier2="Draw a bar of 100 with parts 36, 22 and ?.",
        watch="Writing 58. Response: “58 cm is cut. What is left?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the decimal for each part.",
        steps=["Count the shaded columns, then squares: 45. Write 0.45.", "45 + 55 = 100. Write 0.55."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 45}],
        point="Shaded and not shaded make 1 whole.",
        tell="“Count full columns in tens first.”", ell="Frame: “___ hundredths are shaded.”",
        tier2="Count with a finger on each column.", watch="Writing 0.65 for not shaded. Response: “Do 45 and 65 make 100?”"),
    _gd(intro="In this problem we use the bond to 100 for the bond to 1.",
        steps=["75 + 25 = 100.", "So 75 hundredths + 25 hundredths = 1.", "Write 0.25."],
        tools=[{"k": "hundred", "shade": list(range(1, 76))}, {"k": "decimalgrid", "grid": 100, "shaded": 75}],
        point="Same digits: 75 + 25 = 100, so 0.75 + 0.25 = 1.",
        tell="“Do the bond to 100 first.”", ell="Frame: “75 and ___ make 100.”",
        tier2="Use a hundred square.", watch="Writing 0.35 (7 + 3, 5 + 5). Response: “Count on from 75 to 100.”"),
    _gd(intro="In this problem we make 1 whole with fractions.",
        steps=["1 whole is 100/100.", "40 + 60 = 100.", "Write 60."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 40}],
        point="The same bond as fractions: 40/100 + 60/100 = 1.",
        tell="“1 whole is 100/100.”", ell="Frame: “40 hundredths and ___ hundredths make 1.”",
        tier2="Shade 40 on a grid.", watch="Writing 6. Response: “6 tenths is 60 hundredths.”"),
    _gd(intro="In this problem the first part is missing.",
        steps=["? + 19 = 100: 81. Write 0.81.", "? + 1 = 100: 99. Write 0.99."],
        tools=[{"k": "partwhole", "whole": 1, "parts": ["?", 0.19]}, {"k": "decimalgrid", "grid": 100, "shaded": 19}],
        point="★★ A missing first part: the same bond to 100.",
        tell="“0.01 is 1 hundredth.”", ell="Frame: “___ hundredths and 19 hundredths make 1.”",
        tier2="Count on from 19 to 100 in tens then ones.", watch="Writing 0.91 for ? + 0.19. Response: “Do 91 and 19 make 100?”"),
    _gd(intro="In this problem we read a bead rack in hundredths.",
        steps=["Count the left beads: 52.", "52 + 48 = 100.", "Write 0.52 + 0.48 = 1."],
        tools=[{"k": "rekenrek", "beads": 100, "show": 52}],
        point="★★ Each bead is 1 hundredth.",
        tell="“Count the full rows in tens.”", ell="Frame: “___ hundredths are on the left.”",
        tier2="Cover the right side first.", watch="Writing 0.5 + 0.5. Response: “Count the beads, not the rows.”"),
    _gd(intro="In this problem we find the bonds that make 1 whole.",
        steps=["Change each number to hundredths.", "Do they make 100 hundredths?", "Circle 0.4 + 0.6 and 0.37 + 0.63."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 37, "shaded2": 63}],
        point="★★ 0.04 + 0.6 is 4 + 60 = 64 hundredths: not 1.",
        tell="“0.04 is 4 hundredths. 0.6 is 60 hundredths.”", ell="Forced choice per pair: “1 whole or not?”",
        tier2="Shade each pair on a grid.", watch="Circling 0.04 + 0.6. Response: “4 hundredths and 60 hundredths make 64.”"),
    _gd(intro="In this problem we find the money left from QR 1.",
        steps=["QR 1 is 100 dirhams.", "45 + 55 = 100.", "Write QR 0.55."],
        tools=[{"k": "coins", "bills": [1], "price": "QR 0.45"}, {"k": "decimalgrid", "grid": 100, "shaded": 45}],
        point="★★★ QR 1 = 100 dirhams, so money bonds to QR 1 are bonds to 100.",
        tell="“QR 1 is 100 dirhams.”", ell="Frame: “Joud has QR ___ left.”",
        tier2="Use play coins to count on from 0.45 to 1.", watch="Writing QR 0.65. Response: “Do 45 and 65 make 100?”",
        reveals="Uses bonds to 1 with money."),
    _gd(intro="In this problem we make 1 whole with 3 parts.",
        steps=["0.25 + 0.25 = 0.50.", "50 + 50 = 100.", "Write 0.5 (or 0.50)."],
        tools=[{"k": "partwhole", "whole": 1, "parts": [0.25, 0.25, "?"]}, {"k": "decimalgrid", "grid": 100, "shaded": 25, "shaded2": 25}],
        point="★★★ Add the known parts, then find the bond to 1.",
        tell="“Add the two 0.25 first.”", ell="Frame: “25 hundredths and 25 hundredths make ___.”",
        tier2="Shade 25 and 25 on a grid.", watch="Writing 0.75. Response: “There are two 0.25 parts.”",
        reveals="Partitions 1 into 3 parts."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a bond to 1 two ways.",
        steps=["34 + 66 = 100. Write 0.66.", "Write 34/100 + 66/100 = 1."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 34}],
        point="A hundredths bond as a decimal and a fraction.", ell="Read the prompt aloud.",
        tier2="Allow a hundred grid.", watch="Writing 0.76. Response: “Count on from 34 to 100.”",
        reveals="Hundredths bonds as a decimal and a fraction."),
    _gd(intro="In this problem we check Maha. Maha says 0.8 + 0.92 = 1.",
        steps=["0.8 is 80 hundredths.", "80 + 20 = 100.", "Circle No. Write 0.2."],
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 80}],
        point="Do not mix tenths and hundredths.", ell="Frame: “Maha is not correct because ___.”",
        tier2="Allow a hundred grid.", watch="Circling Yes. Response: “How many hundredths is 0.8?”",
        reveals="Students who agree with Maha need the grid again tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">45 + 38 =</p>', a="83", slide="45 + 38 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Write the time.<div class="vis">{svg.clock(8, 15, r=70)}</div><p class="frame">{BOX} : {BOX}</p>', a="8:15 (quarter past 8)",
         slide="Write the time.", strand="Time", when="last term", calc=False),
    dict(q=f'Find the total.<div class="vis">{coins_svg([25, 25, 10, 5], grade="Grade 3")}</div><p class="frame">{BOX} dh</p>', a="65 dh",
         slide="Find the total: 25 dh, 25 dh, 10 dh and 5 dh. ___ dh", strand="Money", when="last month", calc=False),
    dict(q=f'15 dots in 3 equal rows. Write the division.<div class="vis">{svg.dot_array(3, 5, r=12, gap=34)}</div><p class="frame">15 ÷ 3 = {BOX}</p>',
         a="5", slide="15 dots in 3 equal rows. 15 ÷ 3 = ___", strand="Divide", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find 2 numbers of hundredths that make 1 whole. 100 hundredths make 1 whole."

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wadd, wdiv, DG, CLK, MON, PW, EG, ARR, BAR  # noqa: E402

DGH = lambda n, n2=None: DG(n, n2, grid=100)
HS = lambda n: {"k": "hundred", "shade": list(range(1, n + 1))}


def whole(a, extra=None):
    """support card: a hundredths and how many more make 1 whole."""
    b = 100 - a
    return S([f"Shade {a} squares of a hundred square.", f"Count the white squares: {b}. Count on from {a} to 100 in tens, then ones.", f"0.{a:02d} + 0.{b:02d} = 1."],
             [f"Draw a bar of 100. Shade {a}.", f"The other part is 100 − {a} = {b}: 0.{b:02d}."], "“100 hundredths make 1 whole.”", [DGH(a), PW(1, [f"0.{a:02d}", "?"])], extra)


done(L, warm=[
    wadd(45, 38),
    W("In this box we read the time 8:15.", ["The hour hand is just past 8.", "The minute hand is on 3: 15 minutes.", "8:15, quarter past 8."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 8:15.",
      "Writing 3:08. Response: “The short hand is the hour.”", [CLK("8:15")],
      S(["Set a real clock to 8:15.", "Count the minute hand in 5s: 15."], ["Draw a clock. Shade 1 quarter after 12.", "Write 8:15."], "“Quarter past is 15 minutes.”", [CLK("8:15")])),
    W("In this box we find the total of 25 dh, 25 dh, 10 dh and 5 dh.", ["Count the biggest coins first: 25, 50.", "Count on: 60, 65.", "65 dh."],
      "Count on from the biggest coin.", "Frame: “The total is ___ dh.”", "Give play coins: 25, 25, 10 and 5 dh.",
      "Writing 4 (counts the coins). Response: “Read the number on each coin.”", [MON([], [25, 25, 10, 5])],
      S(["Lay the coins in a row, biggest first.", "Count on: 25, 50, 60, 65."], ["Draw 4 circles: 25, 25, 10, 5.", "Write the running total under each."], "“Count on from the biggest coin.”", [MON([], [25, 25, 10, 5])])),
    W("In this box we find 15 ÷ 3 with 15 dots in 3 rows.", ["There are 3 equal rows.", "Count one row: 5.", "15 ÷ 3 = 5."],
      "Equal rows show division: 15 shared into 3 rows.", "Frame: “15 shared into 3 rows is ___ in each.”", "Share 15 counters into 3 rows.",
      "Writing 3 or 45. Response: “How many in ONE row?”", [ARR(3, 5, showTotal=True)],
      S(["Share 15 counters into 3 rows, one at a time.", "Count one row: 5."], ["Draw the 3 rows of dots.", "Ring one row: 5."], "“15 shared into 3 rows is 5 each.”", [ARR(3, 5, showTotal=True), EG(3, 5, 15)])),
], sup={
    "prereq": [
        S(["Shade 60 on a hundred square.", "Count on in tens to 100: 70, 80, 90, 100. 4 tens."], ["Draw a bar of 100. Shade 60.", "The other part is 40."], "“60 and 40 make 100.”", [HS(60), BAR([60, "?"], whole=100)]),
        S(["Fold a strip into 10 tenths. Shade 7.", "Count the white parts: 3 tenths."], ["Draw a bar in 10 parts. Shade 7.", "0.7 + 0.3 = 1."], "“7 tenths and 3 tenths make 1 whole.”", [DG(7, grid=10)]),
        S(["Count the squares of a hundred square in tens: 10 columns of 10.", "100 small squares."], ["Draw the hundred square.", "Each small square is 1 hundredth."], "“100 hundredths make 1 whole.”", [DGH(100)]),
    ],
    "ido": [whole(91), whole(23)],
    "wedo": [
        S(["Use a 100-bead string. Push 34 beads left.", "Count the beads on the right: 66."], ["Draw a bar of 100: 34 and 66.", "0.34 + 0.66 = 1."], "“Left and right make 100 hundredths.”", [{"k": "rekenrek", "beads": 100, "show": 34}, DGH(34)]),
        whole(85),
        S(["Shade 0.6 on a hundred square: 6 columns = 60 squares.", "Count the white squares: 40, not 94."], ["Draw a bar of 100. Shade 60.", "60 + 40 = 100: 0.6 + 0.4 = 1."], "“0.6 is 60 hundredths.”", [DGH(60)]),
        S(["Cut 1 m of string (100 cm). Cut off 36 cm and 22 cm.", "Measure what is left: 42 cm."], ["Draw a bar of 100 cm: 36, 22 and ?.", "36 + 22 = 58. 100 − 58 = 42."], "“Add the parts you cut. Then find the rest of 100.”",
          [BAR([36, 22, "?"], whole=100, unit="cm"), DGH(36, 22)]),
    ],
    "youdo": [
        whole(45), whole(75),
        S(["Shade 40 squares of a hundred square.", "Count the white squares: 60."], ["Draw a bar of 100. Shade 40.", "40/100 + 60/100 = 1."], "“100 hundredths make 1 whole.”", [DGH(40)]),
        S(["Shade 19 squares. Count the white squares: 81.", "Shade 1 square. Count the white squares: 99."], ["Draw 2 bars of 100.", "100 − 19 = 81. 100 − 1 = 99."], "“Find the rest of 100.”", [DGH(19), DGH(1)]),
        S(["Use a 100-bead string. Push 52 beads left.", "Count the beads on the right: 48."], ["Draw a bar of 100: 52 and ?.", "52 + 48 = 100."], "“Left and right make 100 hundredths.”", [{"k": "rekenrek", "beads": 100, "show": 52}]),
        S(["Shade each bond on a hundred square.", "Check: do the 2 parts fill all 100 squares?"], ["Write each part in hundredths: 40 + 60, 37 + 63.", "Circle the bonds that make 100."], "“Change to hundredths. Do they make 100?”", [DGH(37, 63), DGH(40, 60)]),
        S(["Show QR 1 as 100 dh in coins. Take away 45 dh.", "Count the coins left: 55 dh."], ["Draw QR 1 as a hundred square. Shade 45.", "Count the white squares: 55."], "“QR 1 is 100 dirhams.”", [DGH(45), MON([], [50, 25, 10, 10, 5])]),
        S(["Shade 25 squares in one color and 25 in another.", "Count the white squares: 50."], ["Draw a bar of 100: 25, 25, ?.", "25 + 25 = 50. 100 − 50 = 50: 0.5."], "“Add the parts you know. Then find the rest.”", [DGH(25, 25), PW(1, ["0.25", "0.25", "?"])]),
    ],
    "exit": [
        whole(34),
        S(["Shade 0.8 on a hundred square: 8 columns = 80 squares.", "Count the white squares: 20, not 92."], ["Draw a bar of 100. Shade 80.", "80 + 20 = 100: 0.8 + 0.2 = 1."], "“0.8 is 80 hundredths.”", [DGH(80)]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 45, "b": 38, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 45, "b": 38, "mode": "steps"}, {"k": "pvchart", "digits": 83}],
        [{"k": "clock", "time": "8:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "coins", "bills": [], "coins": [25, 25, 10, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]], "label": "dh"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
    ],
    "prereq": [
        [{"k": "hundred", "shade": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60]}, {"k": "barmodel", "mode": "partwhole", "parts": [60, "?"], "whole": 100}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 60, "+60"], [60, 100, "+40"]]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 0}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.0, "show": "?", "answer": "0.00"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.00"}],
    ],
    "ido": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 91}, {"k": "numberline", "from": 0.9, "to": 1.0, "decimals": 2, "labels": "ends", "marks": [{"at": 0.91, "show": "?", "answer": "0.91"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.91"}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 23}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.23, "show": "?", "answer": "0.23"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}],
    ],
    "wedo": [
        [{"k": "rekenrek", "beads": 100, "show": 34}, {"k": "decimalgrid", "grid": 100, "shaded": 34}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.34, "show": "?", "answer": "0.34"}]}],
        [{"k": "partwhole", "whole": 1, "parts": [0.85, "?"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}, {"k": "decimalgrid", "grid": 100, "shaded": 85}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.6, "show": "?", "answer": "0.60"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.60"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [36, 22, "?"], "answer": 42, "unit": "cm"}, {"k": "decimalgrid", "grid": 100, "shaded": 58}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.58, "show": "?", "answer": "0.58"}]}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
        [{"k": "hundred", "shade": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75]}, {"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.75, "show": "?", "answer": "0.75"}]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 40}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.40"}],
        [{"k": "partwhole", "whole": 1, "parts": ["?", 0.19]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.19"}, {"k": "decimalgrid", "grid": 100, "shaded": 19}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 52}, {"k": "rekenrek", "beads": 100, "show": 52}, {"k": "partwhole", "whole": 1, "parts": ["0.52", "?"], "answer": "0.48"}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 37, "shaded2": 63}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.37, "show": "?", "answer": "0.37"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.37"}],
        [{"k": "coins", "bills": [1], "price": "QR 0.45"}, {"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}],
        [{"k": "partwhole", "whole": 1, "parts": [0.25, 0.25, "?"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}, {"k": "decimalgrid", "grid": 100, "shaded": 25, "shaded2": 25}],
    ],
    "exit": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 34}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.34, "show": "?", "answer": "0.34"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "numberline", "from": 0.8, "to": 0.9, "decimals": 2, "labels": "ends", "marks": [{"at": 0.8, "show": "?", "answer": "0.80"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.80"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "base10", "a": 45, "b": 38, "op": "+", "cols": ["T", "O"]}, {"k": "pvchart", "digits": 83}),
        ({"k": "clock", "time": "8:15"}, {"k": "clock", "time": "8:15"}),
        ({"k": "coins", "bills": [], "coins": [25, 25, 10, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]], "label": "dh"}),
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "hundred", "shade": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60]}, {"k": "barmodel", "mode": "partwhole", "parts": [60, "?"], "whole": 100}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}),
        ({"k": "decimalgrid", "shaded": 100, "grid": 100}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.0, "show": "?", "answer": "0.00"}]}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 91, "grid": 100}, {"k": "numberline", "from": 0.9, "to": 1.0, "decimals": 2, "labels": "ends", "marks": [{"at": 0.91, "show": "?", "answer": "0.91"}]}),
        ({"k": "decimalgrid", "shaded": 23, "grid": 100}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.23, "show": "?", "answer": "0.23"}]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.34, "show": "?", "answer": "0.34"}]}, {"k": "rekenrek", "beads": 100, "show": 34}),
        ({"k": "decimalgrid", "shaded": 85, "grid": 100}, {"k": "partwhole", "whole": 1, "parts": [0.85, "?"]}),
        ({"k": "decimalgrid", "shaded": 60, "grid": 100}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.6, "show": "?", "answer": "0.60"}]}),
        ({"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.58, "show": "?", "answer": "0.58"}]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [36, 22, "?"], "answer": 42, "unit": "cm"}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 45, "grid": 100}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}),
        ({"k": "decimalgrid", "shaded": 75, "grid": 100}, {"k": "hundred", "shade": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75]}),
        ({"k": "decimalgrid", "shaded": 40, "grid": 100}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}),
        ({"k": "decimalgrid", "shaded": 19, "grid": 100}, {"k": "partwhole", "whole": 1, "parts": ["?", 0.19]}),
        ({"k": "rekenrek", "beads": 100, "show": 52}, {"k": "decimalgrid", "grid": 100, "shaded": 52}),
        ({"k": "decimalgrid", "shaded": 37, "shaded2": 63, "grid": 100}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.37, "show": "?", "answer": "0.37"}]}),
        ({"k": "coins", "bills": [1], "price": "QR 0.45"}, {"k": "decimalgrid", "grid": 100, "shaded": 45}),
        ({"k": "decimalgrid", "shaded": 25, "shaded2": 25, "grid": 100}, {"k": "partwhole", "whole": 1, "parts": [0.25, 0.25, "?"]}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 34, "grid": 100}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.34, "show": "?", "answer": "0.34"}]}),
        ({"k": "decimalgrid", "shaded": 80, "grid": 100}, {"k": "numberline", "from": 0.8, "to": 0.9, "decimals": 2, "labels": "ends", "marks": [{"at": 0.8, "show": "?", "answer": "0.80"}]}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
