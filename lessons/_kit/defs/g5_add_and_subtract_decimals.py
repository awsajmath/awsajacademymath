"""G5 · Add and subtract decimals.
Sources: WRM Y6 Spring Block 3 (Decimals) Step 4 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: place value charts (tens to thousandths) with the two numbers and
the decimal points lined up on one fixed line, placeholder zeros in orange. Plain decimal calculations get the
sheet's grid paper so the columns line up."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w07_g5 import pv_calc
import svg

L = dict(
    id="G5_Add_and_subtract_decimals", warm_h=30, check_h=46,
    tools=["pvchart", "counters", "grid", "numberline"],
    grade="Grade 5",
    title="Add and subtract decimals",
    ican="I can add and subtract decimals by lining up the decimal points and exchanging 10 for 1 when I need to.",
    ccss="5.NBT.B.7",
    wrm="WRM Year 6 · Spring Block 3 · Step 4",
    warm_domains=["Fractions", "Geometry", "Measurement", "Data"],
    warm=[
        dict(low=dict(q=f'Circle the fraction equal to ½.{choices(["2/6", "3/6", "4/6"])}', a="3/6", slide="Which fraction is equal to ½: 2/6, 3/6 or 4/6?"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">⅔ {SBOX} 5/9</p>', a="> (⅔ = 6/9, and 6/9 > 5/9)", slide="Write <, > or =: ⅔ ___ 5/9")),
        dict(low=dict(q=f'How many right angles does a rectangle have?<p class="big">{BOX}</p>', a="4", slide="How many right angles does a rectangle have?"),
             high=dict(q=f'Which shape has exactly 1 pair of parallel sides?{choices(["square", "trapezoid", "rhombus"])}', a="trapezoid", slide="Which shape has exactly 1 pair of parallel sides: square, trapezoid or rhombus?")),
        dict(low=dict(q=f'A square has sides of 6 cm.<p class="frame">Perimeter = {SBOX} cm</p>', a="24 cm", slide="A square has sides of 6 cm. Perimeter = ___ cm"),
             high=dict(q=f'A rectangle is 9 m long and 7 m wide.<p class="frame">Area = {SBOX} m²</p>', a="63 m²", slide="A rectangle is 9 m long and 7 m wide. Area = ___ m²")),
        dict(low=dict(q=f'Votes: football 9, basketball 6, tennis 4. How many more voted for football than tennis?<p class="big">{BOX}</p>', a="5", slide="Votes: football 9, basketball 6, tennis 4. How many more voted for football than tennis?"),
             high=dict(q=f'Goals in 3 games. Team A: 3, 5, 4. Team B: 6, 2, 5. Which team scored more goals? By how many?<p class="frame">Team {SBOX} by {SBOX}</p>', a="Team B by 1 (13 goals; Team A 12)", slide="Goals in 3 games. Team A: 3, 5, 4. Team B: 6, 2, 5. Which team scored more? By how many?")),
    ],
    prereq=[
        dict(q=f'<p class="big">3.1 = {BOX} tenths</p>', a="31", slide="3.1 = ___ tenths"),
        dict(q=f'10 hundredths = 1 ___{choices(["one", "tenth", "ten"])}', a="tenth", slide="10 hundredths = 1 ___ : one, tenth or ten?"),
        dict(q=f'<p class="big">458 + 276 = {SBOX}</p>', a="734", slide="458 + 276 = ___"),
    ],
    intro=dict(
        vocab=[("decimal point", "the dot between the ones and the tenths"), ("exchange", "swap 10 of one place for 1 of the next"),
               ("placeholder zero", "a 0 that fills an empty column")],
        svg=pv_calc("2.5", "3.16", "+", "5.66", pad=True),
        rule="Line up the decimal points. Start with the smallest column. Exchange 10 for 1 when you need to.",
        stem="___ hundredths + ___ hundredths = ___ hundredths. Can I make an exchange?",
    ),
    ido=[
        dict(prompt="Work out 2.5 + 3.16 on the place value chart.",
             svg=pv_calc("2.5", "3.16", "+"),
             work=S("2.5 + 3.16 = □"), a="5.66",
             notes="DO: Write 2.5 and 3.16 in the chart. SAY: “The decimal points are on one line. Tenths under tenths.” Write an orange 0 in the empty hundredths: “2.5 is 2.50. The 0 fills the column.” THINK ALOUD: “0 hundredths + 6 hundredths = 6 hundredths. 5 tenths + 1 tenth = 6 tenths. 2 ones + 3 ones = 5 ones.” 5.66."),
        dict(prompt="Work out 3.108 + 2.154. Which column needs an exchange?",
             svg=pv_calc("3.108", "2.154", "+"),
             work=S("3.108 + 2.154 = □"), a="5.262",
             notes="SAY: “8 thousandths + 4 thousandths = 12 thousandths. 10 thousandths make 1 hundredth.” Write 2, and a small 1 at the top of the hundredths. “0 + 5 + 1 = 6 hundredths. 1 + 1 = 2 tenths. 3 + 2 = 5 ones.” 5.262."),
        dict(prompt="Work out 3.18 − 1.6. Exchange 1 one for 10 tenths.",
             svg=pv_calc("3.18", "1.6", "−"),
             work=S("3.18 − 1.6 = □"), a="1.58",
             notes="DO: Line up the points. “8 hundredths − 0 = 8 hundredths.” ASK: “1 tenth − 6 tenths? Not enough.” SAY: “Exchange 1 one for 10 tenths: now 11 tenths and 2 ones.” Cross out 3, write 2; write 11 in the tenths. “11 − 6 = 5 tenths. 2 − 1 = 1 one.” 1.58."),
    ],
    wedo=[
        dict(prompt="Work out 6.73 − 1.3 on the place value chart.",
             svg=pv_calc("6.73", "1.3", "−"),
             work=S("6.73 − 1.3 = □"), a="5.43",
             notes="ASK: “Where does 1.3 go? Line up the points.” Partners write a 0 in the empty hundredths. “3 − 0 = 3. 7 − 3 = 4. 6 − 1 = 5.” 5.43."),
        dict(prompt="Work out 15.027 + 9.58.",
             work=S("15.027 + 9.58 = □"), a="24.607",
             notes="On grid paper: line up the points first. Partner A says the column, partner B adds. “8 + 2 = 10 hundredths: exchange for 1 tenth. 5 + 9 = 14 ones: exchange for 1 ten.” 24.607."),
        dict(prompt="Work out 0.468 − 0.28.",
             work=S("0.468 − 0.28 = □"), a="0.188",
             notes="ASK: “6 hundredths − 8 hundredths?” Not enough. “Exchange 1 tenth for 10 hundredths: 16 − 8 = 8.” Then 3 tenths − 2 tenths = 1 tenth. 0.188."),
        dict(prompt="A bottle holds 1.5 L of water. Sara drinks 0.65 L. How much water is left?",
             work=S("1.5 − 0.65 = □ L"), a="0.85 L",
             notes="ASK: “Add or subtract? Why?” Write 1.5 as 1.50. “0 − 5: exchange 1 tenth for 10 hundredths. 10 − 5 = 5. 4 − 6: exchange 1 one for 10 tenths. 14 − 6 = 8.” 0.85 L."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the place value chart. 12.35 + 4.12 = ?",
             svg=pv_calc("12.35", "4.12", "+"), work=S("12.35 + 4.12 = □"), a="16.47"),
        dict(stars=1, prompt="Use the place value chart. 18.62 − 4.31 = ?",
             svg=pv_calc("18.62", "4.31", "−"), work=S("18.62 − 4.31 = □"), a="14.31"),
        dict(stars=1, prompt="Use the place value chart. 6.48 + 2.35 = ? Make an exchange.",
             svg=pv_calc("6.48", "2.35", "+"), work=S("6.48 + 2.35 = □"), a="8.83"),
        dict(stars=2, prompt="Work out 31.05 + 2.36.", work=S("31.05 + 2.36 = □"), a="33.41"),
        dict(stars=2, prompt="Work out 23.42 − 1.06.", work=S("23.42 − 1.06 = □"), a="22.36"),
        dict(stars=2, prompt="Work out 1.825 + 4.67.", work=S("1.825 + 4.67 = □"), a="6.495"),
        dict(stars=3, prompt="Tiny says: “11.84 − 5.3 = 11.31.” Is Tiny correct? Explain.",
             svg=svg.speech("Tiny", "11.84 − 5.3 = 11.31", 230),
             work=yes_no() + f'<p class="frame">11.84 − 5.3 = {SBOX}</p>' + lines(1),
             a="No. Tiny lined up the last digits, not the decimal points. 11.84 − 5.30 = 6.54."),
        dict(stars=3, prompt="Plank A is 0.56 m. Plank B is 1.12 m. Plank C is 0.145 m shorter than plank B. What is the total length of all three planks?",
             work=S("Plank C = □ m", "Total = □ m"), a="Plank C = 0.975 m. Total = 2.655 m."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 12.25 + 3.09. Line up the decimal points.",
             work=S("12.25 + 3.09 = □"), a="15.34"),
        dict(wide=True, prompt="Work out 12.25 − 3.09. Where did you exchange?",
             work=S("12.25 − 3.09 = □") + lines(1), a="9.16. Exchange 1 tenth for 10 hundredths (5 − 9) and 1 ten for 10 ones (2 − 3)."),
    ],
)

# ---------- Guide D (Y6 Spr B3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 4 · Add and subtract decimals"
L["guide_url"] = "https://drive.google.com/file/d/1y7dNuj1BsEgB1tfnjo_uyuAbvT49Pe38/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Add and subtract decimals by lining up the decimal points so each digit sits in its own column, then working column by column from the smallest and exchanging 10 for 1 when needed: “Line up the points. Smallest column first. Can I make an exchange?”</p>
<div class="dnm"><b>Do not miss:</b> line up the decimal points, not the last digits (5.3 goes under 11.84 as 5.30). Fill empty columns with a placeholder 0.</div>
<h4>Key model</h4><p>Place value chart (tens to thousandths) beside the written column method on grid paper.</p>
<h4>Avoid</h4><p>Lining up the last digits. Saying “borrow”: say “exchange 1 one for 10 tenths”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, geometry, measurement, data.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3.1 = 31 tenths.</li><li>10 hundredths = 1 tenth.</li><li>458 + 276 = 734 in columns.</li></ul>
<div class="dnm"><b>Gate:</b> if students line up the last digits, stop. Build both numbers on the place value chart: tenths under tenths, so 5.3 is 5.30.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>decimal point</b> = the dot between the ones and the tenths</li><li><b>exchange</b> = swap 10 of one place for 1 of the next</li><li><b>placeholder zero</b> = a 0 that fills an empty column</li></ul>
<h4>Routine</h4><p>Line up the points → fill empty columns with 0 → smallest column first → “Can I make an exchange?” → next column.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>2.5 + 3.16: points in line, placeholder 0, no exchange.</li><li>3.108 + 2.154: 10 thousandths → 1 hundredth.</li><li>3.18 − 1.6: 1 one → 10 tenths.</li></ol>
<h4>Watch for</h4><ul><li><b>Last digits lined up:</b> “Point under point. Tenths under tenths.”</li><li><b>Column of 10 or more left as it is:</b> “10 or more? Make an exchange.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the column and its value. Partner B adds or subtracts and asks “Can I make an exchange?” Swap.</p>
<h4>Watch for</h4><ul><li><b>Taking the smaller digit from the bigger one (6 − 8 → 2):</b> “The top digit is too small. Exchange first.”</li><li><b>Empty column skipped:</b> “Write a 0 first.”</li></ul>
<h4>If stuck</h4><p>Back to counters on the chart: move 10 counters into the next column and say “10 of these = 1 of these”.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts, counters and grid paper on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: line up the points, column method, one exchange. Leave ★★★ (Tiny, planks) until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>12.25 + 3.09 = 15.34. Shows: points lined up, exchange in addition.</li><li>12.25 − 3.09 = 9.16. Shows: exchange in subtraction, and can say where.</li></ul>
<h4>Show call</h4><p>Max lined up the last digits: 6.2 + 1.35 = 1.97. “Where should 6.2 go?” (6.20 + 1.35 = 7.55)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The decimal points are lined up.” “I exchange 10 ___ for 1 ___.”</p><h4>Support</h4><p>Place value chart, place value counters, grid paper.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a ruler.")
for p, g in zip(L["prereq"], [
    _gd(point="Ones as tenths: 3.1 = 31 tenths.", say="“3 ones is 30 tenths. And 1 more tenth?”",
        ell="Frame: “3.1 is ___ tenths.”", tier2="Counters: 3 ones swapped for 30 tenths, plus 1.",
        watch="Writing 4 or 3.1. “Each one is 10 tenths. 30 + 1.”",
        stuck="Gate: if exchange is weak, do the TA pre-teach with counters first."),
    _gd(point="10 hundredths make 1 tenth.", say="“10 of these make 1 of the next column.”",
        ell="Point to the columns as you say “hundredths, tenths”.", tier2="Swap 10 hundredths counters for 1 tenth counter.",
        watch="Choosing “one”. “10 hundredths is 0.10: 1 tenth.”"),
    _gd(point="Whole-number column addition with exchange.", say="“Ones first. 8 + 6 = 14: exchange.”",
        ell="Frame: “8 ones and 6 ones make 14 ones.”", tier2="Grid paper with the columns labeled H, T, O.",
        watch="Writing 6,124 or 624. “14 ones: write 4, exchange 1 ten.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Line up the decimal points. Add or subtract one column at a time, smallest first. Exchange 10 for 1.",
                       ell="Pre-teach 3 words: decimal point, exchange, placeholder zero. Point to the dot line on the chart.",
                       student="“___ hundredths + ___ hundredths = ___ hundredths. Can I make an exchange?” Choral, partner, alone.",
                       tier2="Place value chart and counters beside the written method. Grid paper holds the columns.")
for p, g in zip(L["ido"], [
    _gd(point="Points in line; 2.5 is 2.50: 5.66.", say="“Tenths under tenths. The 0 fills the column.”",
        student="“The decimal points are lined up.”",
        steps="1. Line up the points. 2. Write 0 in the empty hundredths. 3. 0 + 6 = 6. 4. 5 + 1 = 6. 5. 2 + 3 = 5.",
        ell="Point to each column and say its name before adding.", tier2="Build both numbers with counters on the chart.",
        watch="Writing 2.5 under the 16 of 3.16 (3.41). “Is the 5 tenths or hundredths? Point to its column.”"),
    _gd(point="10 thousandths → 1 hundredth: 5.262.", say="“12 thousandths. Can I make an exchange?”",
        student="“I exchange 10 thousandths for 1 hundredth.”",
        steps="1. 8 + 4 = 12 thousandths. 2. Write 2, exchange 1. 3. 0 + 5 + 1 = 6. 4. 1 + 1 = 2. 5. 3 + 2 = 5.",
        ell="Act it out: 10 small counters in, 1 bigger counter out.", tier2="Counters: bundle 10 thousandths.",
        watch="Writing 12 in one column (5.2512). “One digit per column. Exchange the 10.”"),
    _gd(point="Exchange 1 one for 10 tenths: 1.58.", say="“1 tenth − 6 tenths? Not enough. Exchange 1 one.”",
        student="“I exchange 1 one for 10 tenths, so I can subtract.”",
        steps="1. 8 − 0 = 8. 2. 1 − 6: exchange 1 one. 3. 11 − 6 = 5. 4. 2 − 1 = 1.",
        ell="Teach “not enough” with an empty-hands gesture.", tier2="Counters: break 1 one into 10 tenths.",
        watch="Doing 6 − 1 = 5 in the tenths and 3 − 1 = 2 (2.58). “Top minus bottom. 1 − 6 needs an exchange.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Line up 1.3 under 6.73: 5.43.", say="“Where does the 1 of 1.3 go? The ones.”",
        ell="Frame: “1.3 is 1.30.”", tier2="Write 1.30 with an orange 0 first.",
        watch="Lining up the 3 under the 3 (6.60). “Point under point.”"),
    _gd(point="Two exchanges in addition: 24.607.", say="“10 hundredths: exchange. 14 ones: exchange.”",
        ell="Partners say each column aloud.", tier2="Grid paper with the point column shaded.",
        watch="Lining up 9.58 under 5.027 at the right (15.985). “Line up the points, then fill with 0s.”"),
    _gd(point="Exchange 1 tenth for 10 hundredths: 0.188.", say="“6 − 8? Exchange 1 tenth.”",
        ell="Frame: “I exchange 1 tenth for 10 hundredths.”", tier2="Counters: 4 tenths 6 hundredths 8 thousandths.",
        watch="Writing 0.228 (8 − 6). “Top minus bottom. Exchange first.”"),
    _gd(point="Subtract in context; 1.5 = 1.50: 0.85 L.", say="“Drinks means less: subtract.”",
        ell="Teach “left” = what is still there.", tier2="Draw a bar: 1.50 L whole, 0.65 L part.",
        watch="Writing 0.65 − 1.5 or 1.15. “Bigger amount on top. Fill the 0.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Add on the chart, no exchange: 16.47.",
        steps="1. Hundredths: 5 + 2 = 7. 2. Tenths: 3 + 1 = 4. 3. Ones: 2 + 4 = 6. 4. Tens: 1.",
        tell="“Start with the smallest column. Keep the point on the line.”",
        ell="Frame: “5 hundredths + 2 hundredths = 7 hundredths.”", tier2="Counters on the chart.",
        watch="Dropping the ten (6.47). “Every column gets a digit: 1 ten.”"),
    _gd(point="Subtract on the chart, no exchange: 14.31.",
        steps="1. 2 − 1 = 1. 2. 6 − 3 = 3. 3. 8 − 4 = 4. 4. Bring down 1 ten.",
        tell="“Top number minus bottom number in each column.”",
        ell="Frame: “6 tenths − 3 tenths = 3 tenths.”", tier2="Cover all but one column.",
        watch="Dropping the ten (4.31). “Is there anything in the tens? Write it.”"),
    _gd(point="Add with one exchange: 8.83.",
        steps="1. 8 + 5 = 13 hundredths. 2. Write 3, exchange 1 tenth. 3. 4 + 3 + 1 = 8. 4. 6 + 2 = 8.",
        tell="“13 is more than 9: make an exchange.”",
        ell="Frame: “I exchange 10 hundredths for 1 tenth.”", tier2="Counters: bundle 10 hundredths.",
        watch="Writing 8.713. “One digit per column. Exchange the 10.”"),
    _gd(point="★★ Grid paper, one exchange: 33.41.",
        steps="1. Line up the points. 2. 5 + 6 = 11: write 1, exchange. 3. 0 + 3 + 1 = 4. 4. 1 + 2 = 3. 5. 3.",
        tell="“Write the point first, in its own place on the grid.”",
        ell="Say each column name as you write it.", tier2="Shade the point column on the grid.",
        watch="Forgetting the exchanged 1 (33.31). “Where did the 10 hundredths go?”"),
    _gd(point="★★ Subtract with an exchange: 22.36.",
        steps="1. 2 − 6: exchange 1 tenth. 2. 12 − 6 = 6. 3. 3 − 0 = 3. 4. 3 − 1 = 2. 5. 2.",
        tell="“Look first: is the top digit big enough?”",
        ell="Frame: “2 − 6? Not enough. I exchange.”", tier2="Counters for the tenths and hundredths.",
        watch="Writing 22.44 (6 − 2). “Top minus bottom. Exchange first.”"),
    _gd(point="★★ Different decimal places: 6.495.",
        steps="1. Write 4.67 as 4.670. 2. 5 + 0 = 5. 3. 2 + 7 = 9. 4. 8 + 6 = 14: exchange. 5. 1 + 4 + 1 = 6.",
        tell="“Fill the empty thousandths with a 0 first.”",
        ell="Frame: “4.67 is 4.670.”", tier2="Place value chart with thousandths.",
        watch="Lining up 4.67 at the right (2.292). “Point under point.”"),
    _gd(point="★★★ Spot Tiny's error: 6.54.",
        steps="1. Write 5.3 as 5.30 under 11.84. 2. 4 − 0 = 4. 3. 8 − 3 = 5. 4. 11 − 5 = 6.",
        tell="“Check where Tiny put the decimal points.”",
        ell="Frame: “Tiny is not correct because ___.”", tier2="Build 11.84 and 5.3 on a chart.",
        watch="Agreeing with Tiny. “Is 11.31 sensible? 11.84 − 5 is about 7.”", reveals="Understands alignment by place value. Skip if overloaded."),
    _gd(point="★★★ Two steps: subtract, then add three lengths: 2.655 m.",
        steps="1. C = 1.12 − 0.145 = 0.975. 2. 0.56 + 1.12 = 1.68. 3. 1.68 + 0.975 = 2.655.",
        tell="“Find plank C first. Then add all three.”",
        ell="Teach “shorter than” = take away.", tier2="Draw three bars and label each length.",
        watch="Adding 0.145 instead of subtracting. “Shorter means less: subtract.”", reveals="Multi-step with mixed decimal places. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="12.25 + 3.09 = 15.34.", reveals="Lines up the points and exchanges in addition.",
        ell="Read it aloud. Point to the grid.", tier2="Grid paper only. No counters.",
        watch="15.214 or 15.24. Note it: re-teach one digit per column."),
    _gd(point="12.25 − 3.09 = 9.16.", reveals="Exchanges in subtraction and can say where.",
        ell="Read it aloud. Teach “where” = which column.", tier2="Allow a place value chart.",
        watch="11.24 (smaller from bigger) or 9.26 (exchange not taken off). Note it: re-teach exchange with counters."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): yb22 upgrade (warm4, intros, tools, calc cells, test formats) ----------
from defs._yb22 import add_intros, add_tools, tf_rows, mc, calc, PV, COL, big_boxes, warm_text, warm_guide, fix_prompts

fix_prompts(L)
def _calc(p, expr, prompt="Find the answer. Line up the decimal points."):
    p.update(prompt=prompt, work=calc(expr + " ="), calc=True)
for p, e in [(L["wedo"][1], "15.027 + 9.58"), (L["wedo"][2], "0.468 − 0.28"), (L["youdo"][4], "23.42 − 1.06"),
             (L["youdo"][5], "1.825 + 4.67"), (L["exit"][0], "12.25 + 3.09")]:
    _calc(p, e)
L["prereq"][2] = dict(q=calc("458 + 276 ="), a="734", slide="458 + 276 = ___", calc=True, guide=L["prereq"][2]["guide"])
L["youdo"][7]["work"] = True            # multi-step: grid paper beside it
L["youdo"][7]["a"] = "Plank C = 1.12 − 0.145 = 0.975 m. Total = 0.56 + 1.12 + 0.975 = 2.655 m."
# test formats: multiple choice (line up the points) and true / false equations
L["youdo"][3] = dict(stars=2, prompt="Find 4.5 + 2.35. Circle the answer.", work=mc(["6.85", "2.80", "6.4", "68.5"]),
                     a="a) 6.85 (4.50 + 2.35)",
                     guide=_gd(point="★★ Line up the points: 4.5 is 4.50, so 4.50 + 2.35 = 6.85.",
                               steps="1. Write 4.5 as 4.50. 2. Line up the points. 3. Add the hundredths, tenths, ones. 4. Circle the match.",
                               tell="“Estimate first: 4 + 2 is about 6. Which choices are near 6?”",
                               ell="Read the choices aloud. Frame: “4.50 + 2.35 = ___.”",
                               tier2="Place value chart with counters; put a 0 card in the empty hundredths.",
                               watch="Circling 2.80 (lined up the last digits: 0.45 + 2.35). Response: “Where are the points? Line them up.”"))
L["exit"][1].update(work=f'<p class="frame">12.25 − 3.09 = {BOX}</p>' + lines(1))
L["student_intro"] = "In this lesson we will add and subtract decimals. We line up the decimal points."
L["warm4"] = [
    dict(q=calc("8 × 7 ="), a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=calc("0.7 + 0.2 ="), a="0.9", slide="0.7 + 0.2 = ___", strand="Decimals", when="last week", calc=True),
    dict(q=calc("3,406 + 2,875 ="), a="6,281", slide="3,406 + 2,875 = ___", strand="Add", when="last month", calc=True),
    dict(q=f'A rectangle is 9 m long and 7 m wide. Find the area.<p class="frame">{BOX} m²</p>', a="63 m²",
         slide="A rectangle is 9 m long and 7 m wide. Find the area.", strand="Measurement", when="last term", calc=False),
]
warm_text(L, "multiply facts (fluency), tenths (last week), column addition (last month), area (last term)")
L["warm_guide"] = warm_guide("Multiplication chart for box 1; tenths counters for box 2; grid paper for box 3; draw the rectangle for box 4.")
add_intros(L,
    prereq=["In this problem we write a decimal in tenths.", "In this problem we exchange 10 hundredths.", "In this problem we add 3-digit numbers."],
    ido=["In this problem we add 2.5 and 3.16 on the chart.", "In this problem we add with an exchange.", "In this problem we subtract with an exchange."],
    wedo=["In this problem we subtract 1.3 from 6.73.", "In this problem we add 15.027 and 9.58 on grid paper.",
          "In this problem we subtract 0.28 from 0.468.", "In this problem we find how much water is left."],
    youdo=["In this problem we add on the chart.", "In this problem we subtract on the chart.", "In this problem we add with an exchange.",
           "In this problem we choose the right sum.", "In this problem we subtract on grid paper.", "In this problem we add on grid paper.",
           "In this problem we check Tiny's answer and explain.", "In this problem we find the length of 3 planks."],
    exit=["In this problem we add 12.25 and 3.09.", "In this problem we subtract 3.09 from 12.25."])
add_tools(L, "prereq", [[PV("3.1", ["O", "t"])], [PV("0.10", ["O", "t", "h"])], [COL("+", "458", "276")]])
add_tools(L, "ido", [[COL("+", "2.5", "3.16")], [COL("+", "3.108", "2.154")], [COL("-", "3.18", "1.6")]])
add_tools(L, "wedo", [[COL("-", "6.73", "1.3")], [COL("+", "15.027", "9.58")], [COL("-", "0.468", "0.28")], [COL("-", "1.5", "0.65")]])
add_tools(L, "youdo", [[COL("+", "12.35", "4.12", "manual")], [COL("-", "18.62", "4.31", "manual")], [COL("+", "6.48", "2.35", "manual")],
                       [COL("+", "4.5", "2.35")], [COL("-", "23.42", "1.06", "manual")], [COL("+", "1.825", "4.67", "manual")],
                       [COL("-", "11.84", "5.3")], [COL("-", "1.12", "0.145"), COL("+", "1.68", "0.975")]])
add_tools(L, "exit", [[COL("+", "12.25", "3.09", "manual")], [COL("-", "12.25", "3.09", "manual")]])
big_boxes(L)
L["youdo"][7]["work"] = S("Plank C = □ m", "Total = □ m").replace(SBOX, BOX)
L["youdo"][7]["multistep"] = True       # multi-step: grid paper beside it (work=True once render_html accepts it)
L["prereq"][2] = dict(q=f'458 + 276 = ? Circle.{choices(["634", "734", "7,314"])}', a="734",
                      slide="458 + 276 = ? 634, 734 or 7,314?", guide=L["prereq"][2]["guide"])
for p in (L["wedo"][1], L["wedo"][2], L["youdo"][4], L["youdo"][5], L["exit"][0]):
    p["prompt"] = "Line up the points."
L["prereq"][2]["q"] = f'458 + 276 = ? Circle.{choices(["634", "734"])}'
L["prereq"][2]["slide"] = "458 + 276 = ? 634 or 734?"
for p in (L["wedo"][1], L["wedo"][2], L["youdo"][4], L["youdo"][5], L["exit"][0]):
    p["prompt"] = ""
L["prereq"][2] = dict(q=f'Circle the greater number.{choices(["0.5", "0.45"])}', a="0.5 (5 tenths is more than 4 tenths)",
                      slide="Which is greater: 0.5 or 0.45?",
                      guide=_gd(intro="In this problem we compare two decimals.", point="Compare the tenths first: 5 tenths is more than 4 tenths.",
                                say="“Line up the points. Which has more tenths?”", ell="Frame: “___ is greater than ___.”",
                                tier2="Place value chart: 0.50 and 0.45, one under the other.",
                                watch="Circling 0.45 because it has more digits. Response: “More digits is not more value. Compare tenths.”",
                                tools=[{"k": "decimalgrid", "shaded": 50, "shaded2": 0}]))
# 3 We Do: the bare 0.468 − 0.28 moves out (the grid cells were too short beside it); the word problem sits beside 15.027 + 9.58
L["wedo"].pop(2)
L["wedo"][1].update(calc=False, prompt="Line up the points. Find the sum.", work=f'<p class="big">15.027 + 9.58 = {BOX}</p>')  # fits the space left on the page
L["wedo"][2]["multistep"] = False
L["youdo"].pop(5)  # 7 You Do: keeps the sheet at 5 pages and Extra Practice at 2
L["ido"].pop(1)  # the thousandths exchange stays in the We Do (15.027 + 9.58); keeps the sheet at 5 pages
L["warm"] = []  # replaced by warm4 (the old rows held slash fractions)
