"""G4 · Mental strategies. Support block lesson (G4 W10).
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 1 teaching slides, worksheet, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: number lines with a big jump and a small
adjusting jump (round and adjust), and column (vertical) calculations on squared cells. Test formats added (Tim, 24 Nov):
column + and −, "mental or column?", 4-option multiple choice, true / false equations, an "Explain why" item and a
2-step word problem in QR with a working grid (work=True). Built by year batch yb30 in the new design."""
import svg
from lessons import BOX, choices, yes_no, lines, _gd
from defs._yb08 import T, INK
from defs._yb30 import add_intros, add_tools, tf_rows, mc, calc, PV, COL, big_boxes, warm_text, warm_guide, fr, vcol, WR

BLUE = "#1f6fb2"
GREEN = "#2e8b57"


def jline(start, big, adj, show=(True, True, True), w=640, fs=28):
    """Round and adjust on a number line (not to scale): a big jump (big) from start drawn above the line, then a small
    jump back (adj) drawn below it. show: which of the 3 numbers (start, after the big jump, the answer) are written;
    False = a box to write in."""
    v0, v1 = start, start + big
    v2 = v1 + adj
    x0, x1 = (60, w - 60) if big > 0 else (w - 60, 60)
    x2 = x1 + (130 if adj > 0 else -130)
    y = 120
    out = f'<line x1="16" y1="{y}" x2="{w - 16}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for x, v, s in ((x0, v0, show[0]), (x1, v1, show[1]), (x2, v2, show[2])):
        out += f'<line x1="{x}" y1="{y - 14}" x2="{x}" y2="{y + 14}" stroke="{INK}" stroke-width="3"/>'
        if s: out += T(x, y + 104, f"{v:,}", fs)
        else: out += f'<rect x="{x - 56}" y="{y + 70}" width="112" height="48" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    m = (x0 + x1) / 2      # big jump above
    out += f'<path d="M {x0} {y - 6} Q {m} {y - 130} {x1} {y - 6}" fill="none" stroke="{BLUE}" stroke-width="3.5"/>'
    sg = 1 if x1 > x0 else -1
    out += f'<polygon points="{x1},{y - 4} {x1 - sg * 14},{y - 16} {x1 - sg * 3},{y - 21}" fill="{BLUE}"/>'
    out += T(m, y - 76, f"{'+' if big > 0 else '−'} {abs(big):,}", fs, fill=BLUE)
    m2 = (x1 + x2) / 2     # small jump (adjust) below
    out += f'<path d="M {x1} {y + 6} Q {m2} {y + 56} {x2} {y + 6}" fill="none" stroke="{GREEN}" stroke-width="3.5"/>'
    sg2 = 1 if x2 > x1 else -1
    out += f'<polygon points="{x2},{y + 4} {x2 - sg2 * 14},{y + 14} {x2 - sg2 * 4},{y + 20}" fill="{GREEN}"/>'
    out += T(m2, y + 62, f"{'+' if adj > 0 else '−'} {abs(adj)}", fs - 2, fill=GREEN)
    s = svg._svg(w, y + 126, out)
    return WR(s) if not all(show) else s


def area_pic(c, r, cell=34):
    """a rectangle of c by r squares (area warm-up)."""
    out = ""
    for i in range(c):
        for j in range(r):
            out += f'<rect x="{4 + i * cell}" y="{4 + j * cell}" width="{cell}" height="{cell}" fill="#e8f1fb" stroke="{INK}" stroke-width="1.6"/>'
    return svg._svg(8 + c * cell, 8 + r * cell, out)


def best(*rows):
    """'Which is better: mental or column?' rows with the 2 words to circle."""
    return ''.join(f'<p class="frame">{e}&nbsp;&nbsp; <span class="pick">mental</span> <span class="pick">column</span></p>' for e in rows)


H4 = "1234"   # vcol reads only the length: 4 columns headed Th, H, T, O
QR = lambda v: f"QR&nbsp;{v}"
NLJ = lambda a, b, lab, ans: {"k": "numberline", "open": True, "from": min(a, b, ans) - 10, "to": max(a, b, ans) + 10,
                              "jumps": [[a, b, lab[0]], [b, ans, lab[1]]], "labels": [a, b, ans]}

L = dict(
    id="G4_Mental_strategies", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "column", "partwhole"],
    grade="Grade 4",
    title="Mental strategies",
    ican="I can add and subtract in my head with facts I know, breaking apart, and round and adjust.",
    ccss="4.NBT.B.4, 3.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 2 · Step 1",
    student_intro="In this lesson we will add and subtract in our heads. We use facts we know, break apart, or round and adjust.",
    warm4=[
        dict(q=calc("9 × 8 ="), a="72", slide="9 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'What is the 7 in 47,215 worth? Circle.{choices(["7", "700", "7,000"])}', a="7,000",
             slide="What is the 7 in 47,215 worth: 7, 700 or 7,000?", strand="Place value", when="last week"),
        dict(q=f'1 km = ? m. Circle.{choices(["10", "100", "1,000"])}', a="1,000", slide="1 km = ? m: 10, 100 or 1,000?",
             strand="Measurement", when="last term"),
        dict(q=f'Find the area.<div class="vis">{area_pic(6, 3)}</div><p class="frame">{BOX} squares</p>', a="18 squares",
             slide="Find the area.", strand="Area", when="last month", calc=False),
    ],
    prereq=[
        dict(q=calc("9 + 7 ="), a="16", slide="9 + 7 = ___", calc=True),
        dict(q=f'Find 1 less than 1,000.<p class="frame">{BOX}</p>', a="999", slide="What is 1 less than 1,000?"),
        dict(q=f'8,030 = ? + 30. Circle.{choices(["8", "800", "8,000"])}', a="8,000", slide="8,030 = ___ + 30: 8, 800 or 8,000?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts: 502 = 500 + 2"), ("adjust", "change it a little to fix it: + 100, then − 1"),
               ("column method", "ones under ones, tens under tens; start with the ones")],
        svg=jline(4368, 100, -1),
        rule="Use a fact you know. Or break apart and add the parts. Or round and adjust: + 99 is + 100, then − 1.",
        stem="To add 99, I add 100, then subtract 1.",
    ),
    ido=[
        dict(prompt="8 + 4 = 12. Complete.", work=fr(f"80 + 40 = {BOX}") + fr(f"800 + 400 = {BOX}") + fr(f"8,000 + 4,000 = {BOX}"),
             a="120. 1,200. 12,000.",
             notes="SAY: “8 ones + 4 ones = 12 ones. So 8 thousands + 4 thousands = 12 thousands.” Same fact, bigger unit. Say the unit each time."),
        dict(prompt="Find 502 + 305. Break apart.", work=fr(f"500 + 300 = {BOX}") + fr(f"2 + 5 = {BOX}") + fr(f"502 + 305 = {BOX}"),
             a="800. 7. 807.",
             notes="SAY: “I break apart 502 into 500 and 2, and 305 into 300 and 5. I add the parts.” 800 + 7 = 807. No column method needed."),
        dict(wide=True, prompt="Find 4,368 + 99. Round and adjust.", svg=jline(4368, 100, -1, show=(True, False, False)),
             work=fr(f"4,368 + 100 = {BOX}") + fr(f"{BOX} − 1 = {BOX}"), a="4,468. 4,468 − 1 = 4,467.",
             notes="SAY: “99 is close to 100. I add 100: 4,468. I added 1 too much, so I subtract 1: 4,467.” Big jump, then small jump back."),
    ],
    wedo=[
        dict(prompt="7 − 3 = 4. Complete.", work=fr(f"700 − 300 = {BOX}") + fr(f"70,000 − 30,000 = {BOX}"), a="400. 40,000.",
             notes="ASK: “7 hundreds − 3 hundreds?” 4 hundreds. “7 ten thousands − 3 ten thousands?” 4 ten thousands: 40,000."),
        dict(prompt="Find 9,070 − 3,060. Break apart.", work=fr(f"9,000 − 3,000 = {BOX}") + fr(f"70 − 60 = {BOX}") + fr(f"9,070 − 3,060 = {BOX}"),
             a="6,000. 10. 6,010.",
             notes="ASK: “How can we break apart 9,070?” 9,000 and 70. Subtract the thousands, then the tens. 6,000 + 10 = 6,010."),
        dict(wide=True, prompt="Find 3,241 − 999. Round and adjust.", svg=jline(3241, -1000, 1, show=(True, False, False)),
             work=fr(f"3,241 − 1,000 = {BOX}") + fr(f"{BOX} + 1 = {BOX}"), a="2,241. 2,241 + 1 = 2,242.",
             notes="ASK: “999 is close to?” 1,000. “We took away 1 too many. Do we add 1 or subtract 1?” Add 1: 2,242."),
        dict(wide=True, prompt="Which is better: mental or column? Circle.", work=best("5,020 + 9,060", "2,456 + 1,378"),
             a="mental (5,000 + 9,000 and 20 + 60: 14,080). column (exchanges in the ones and tens: 3,834).",
             notes="ASK: “Can you see the parts? 5,020 is 5,000 and 20.” Mental. “2,456 + 1,378: many exchanges.” Column is better."),
    ],
    youdo=[
        dict(stars=1, prompt="6 + 3 = 9. Complete.", work=fr(f"600 + 300 = {BOX}") + fr(f"6,000 + 3,000 = {BOX}"), a="900. 9,000."),
        dict(stars=1, prompt="Find the answers. Jump 100.", work=fr(f"4,150 + 100 = {BOX}") + fr(f"4,150 − 100 = {BOX}"), a="4,250. 4,050."),
        dict(stars=1, prompt="Find 3,425 + 2,316. Use the column method.", svg=vcol("3425", "2316", "+", heads=H4), a="5,741"),
        dict(stars=2, prompt="Find 2,360 + 99. Circle the answer.", work=mc(["2,459", "2,461", "2,469", "2,359"]), a="a) 2,459"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("5,000 − 999 = 4,001", "4,826 + 300 = 41,126", "8,240 − 98 = 8,240 − 100 + 2"),
             a="True. False (4,826 + 300 = 5,126). True."),
        dict(stars=2, prompt="Find 6,254 − 2,138. Use the column method.", svg=vcol("6254", "2138", "−", heads=H4), a="4,116"),
        dict(stars=3, prompt="Luay says, “To subtract 999, subtract 1,000. Then subtract 1.” Is Luay right? Explain why.",
             work=yes_no() + lines(2), a="No. 1,000 takes away 1 too many, so add 1 back. 5,241 − 999 = 4,242."),
        dict(stars=3, wide=True, work=True, multistep=True, calc=False,
             prompt=f"The school has {QR('5,300')}. It spends {QR('1,999')} on books. Then it gets {QR('3,000')}. How much money does the school have now?",
             a="5,300 − 1,999 = 3,301 (− 2,000, + 1). 3,301 + 3,000 = 6,301. QR 6,301."),
    ],
    exit=[
        dict(prompt="Use 7 + 3 = 10. Find the sum.", work=fr(f"70,000 + 30,000 = {BOX}"), a="100,000"),
        dict(prompt="Find 3,724 − 999. Round and adjust.", work=fr(f"3,724 − 1,000 = {BOX}") + fr(f"{BOX} + 1 = {BOX}"), a="2,724. 2,725."),
    ],
)

# ---------- Guide D (Y5 Aut B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 1 · Mental strategies"
L["guide_url"] = "https://drive.google.com/file/d/1YjxIp0DR2KDlexgJP6A6UNZWy4eLc0U6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fact we know works for bigger units (8 + 4 = 12, so 8,000 + 4,000 = 12,000); we can break apart and add the parts, or round and adjust: “To add 99, I add 100, then subtract 1.”</p>
<div class="dnm"><b>Do not miss:</b> the adjust goes the other way for subtraction: − 999 is − 1,000, then + 1. Choose mental or column before you calculate.</div>
<h4>Key model</h4><p>Number line: one big jump, then a small jump back. Break apart jottings (500 + 300, 2 + 5).</p>
<h4>Avoid</h4><p>A fixed rule like “always − 1”. Dropping the unit (“6” for 6 thousands). The column method when a mental way is faster.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>9 + 7 = 16 at once (number bonds).</li><li>1 less than 1,000 is 999.</li><li>8,030 = 8,000 + 30.</li></ul>
<div class="dnm"><b>Gate:</b> if number bonds to 20 are not fluent, practice them first (instructional assistant pre-teach: break apart to jump on a number line, 1,700 − 490).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>break apart</b> = split a number into parts: 502 = 500 + 2</li><li><b>adjust</b> = change it a little to fix it: + 100, then − 1</li><li><b>column method</b> = ones under ones; start with the ones</li></ul>
<h4>Routine</h4><p>Read it → choose: fact, break apart, round and adjust, or column → jump it on the line → say it → check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>8 + 4 = 12, so 80 + 40, 800 + 400, 8,000 + 4,000.</li><li>Break apart: 502 + 305 = 800 + 7.</li><li>Round and adjust: 4,368 + 99 = 4,368 + 100 − 1.</li></ol>
<h4>Watch for</h4><ul><li><b>Losing the unit:</b> “6 what? Say the unit: 6 thousands.”</li><li><b>Adjusting the wrong way:</b> “You added too much. Take 1 back.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A chooses the strategy and says why. B does the jumps and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>− 999 then − 1:</b> “You took away 1,000, too much. Give 1 back: + 1.” Draw both jumps.</li><li><b>Column for 5,020 + 9,060:</b> “Can you see the thousands and the tens? Add them in your head.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines and place value charts on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: a known fact in bigger units, break apart, and + 99 / − 999. Leave the 2-step word problem until one strategy is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>70,000 + 30,000 = 100,000: uses 7 + 3 = 10 with the unit.</li><li>3,724 − 999 = 2,725: rounds and adjusts the right way (− 1,000, + 1).</li></ul>
<h4>Show call</h4><p>Show 4,352 + 999. “Round to what? Adjust how?” (+ 1,000, then − 1: 5,351.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“If 8 + 4 = 12, then 8,000 + 4,000 = 12,000.” “To add 99, I add 100, then subtract 1.” “To subtract 999, I subtract 1,000, then add 1.”</p><h4>Support</h4><p>Number line, place value chart, part-whole model, squared paper for the column method.</p>""",
}
warm_text(L, "multiply facts (fluency), place value (last week), area (last month), length units (last term)")
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2; a ruler for box 3; count the squares in rows for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: break apart, adjust and column method.",
                       point="A number line shows why round and adjust works: a big jump that is a bit too far, then a small jump back.",
                       ell="Pre-teach with gestures: two hands apart for break apart; a big arm jump, then a small step back for adjust. Frame: “To add 99, I add 100, then subtract 1.”",
                       student="“To add 99, I add 100, then subtract 1.” “To subtract 999, I subtract 1,000, then add 1.” Choral, partner, alone.",
                       tier2="Use friendly numbers first (687 + 99), then the lesson numbers. Draw every jump.")
G = [
    _gd(point="Number bonds to 20 are the facts we scale up. 9 + 7 = 16 at once.", say="“9 and 1 make 10. 6 more is 16.”",
        ell="Frame: “9 + 7 = 16.”", tier2="Ten frame: fill 10, then 6 more.",
        watch="Counting on in ones. Response: “Make 10 first: 9 + 1, then + 6.”",
        stuck="Gate: if bonds are not fluent, practice them before the lesson."),
    _gd(point="1 less than 1,000 is 999: the number we round 999 to is 1,000.", say="“Count back 1 from 1,000.”",
        ell="Frame: “1 less than 1,000 is 999.”", tier2="Show on a number line from 990 to 1,000.",
        watch="Writing 900 or 9,999. Response: “1 less: only the ones change. 1,000, then 999.”"),
    _gd(point="Break apart into thousands and tens: 8,030 = 8,000 + 30.", say="“How many thousands? How many tens?”",
        ell="Frame: “8,030 is ___ and 30.”", tier2="Part-whole model with 8,030 on top.",
        watch="Circling 800. Response: “Read the place value chart: 8 thousands.”"),
]
for p, g in zip(L["prereq"], G): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Same fact, bigger unit: 8 thousands + 4 thousands = 12 thousands, because each thousand counts like a one.",
        say="“8 ones + 4 ones = 12 ones. 8 thousands + 4 thousands = ?”", student="“If 8 + 4 = 12, then 8,000 + 4,000 = 12,000.”",
        steps="1. Say the fact: 8 + 4 = 12. 2. Name the unit: tens, hundreds, thousands. 3. Write 12 of that unit.",
        ell="Say the unit each time: “12 hundreds is 1,200.”", tier2="Place value counters: 8 thousands and 4 thousands.",
        watch="Writing 1,200 for 8,000 + 4,000. Response: “12 thousands. Say the unit.”"),
    _gd(point="Break apart both numbers, add the parts, then put them together: 800 + 7 = 807.",
        say="“502 is 500 and 2. 305 is 300 and 5.”", student="“I break apart 502 into 500 and 2.”",
        steps="1. Break apart both numbers. 2. Add the hundreds. 3. Add the ones. 4. Put the parts together.",
        ell="Frame: “I break apart ___ into ___ and ___.”", tier2="Part-whole models for 502 and 305.",
        watch="Writing 8,007 or 87. Response: “800 and 7 is 807. Check the places.”"),
    _gd(point="99 is 1 less than 100. Add 100 (too much by 1), then subtract 1: 4,467.",
        say="“99 is close to 100. Add 100. Was that too much? Take 1 back.”", student="“To add 99, I add 100, then subtract 1.”",
        steps="1. Round 99 to 100. 2. Big jump: + 100 = 4,468. 3. Small jump back: − 1 = 4,467.",
        ell="Gesture: big jump forward, small step back.", tier2="Friendly numbers first: 68 + 99.",
        watch="Adding 1 back (4,469). Response: “You added 1 too many. Take it away.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="7 − 3 = 4 works for hundreds and ten thousands: 4 hundreds, 4 ten thousands.", say="“7 hundreds − 3 hundreds?”",
        ell="Frame: “The difference between 7 ___ and 3 ___ is 4 ___.”", tier2="Place value counters; cross out 3.",
        watch="Writing 4,000 for 70,000 − 30,000. Response: “Ten thousands: 4 ten thousands is 40,000.”"),
    _gd(point="Break apart 9,070 and 3,060, subtract thousands, then tens: 6,000 + 10 = 6,010.", say="“How can we break apart these numbers?”",
        ell="Frame: “I break apart 9,070 into ___ and ___.”", tier2="Part-whole models; cover one part at a time.",
        watch="Writing 6,100 or 610. Response: “70 − 60 is 10 ones of tens: 10. Then 6,000 + 10.”"),
    _gd(point="999 is 1 less than 1,000. Subtract 1,000 (1 too many), so add 1 back: 2,242.", say="“We took away too much. Do we add 1 or subtract 1?”",
        ell="Frame: “To subtract 999, I subtract 1,000, then add 1.”", tier2="Forced choice: + 1 or − 1? Then “Why?”",
        watch="Subtracting 1 again (2,240). Response: “You took away 1,000, which is 1 too many. Give 1 back.”"),
    _gd(point="Choose first: easy parts (5,000 and 20) are mental; many exchanges are better in a column.", say="“Can you see the parts? Are there exchanges?”",
        ell="Frame: “___ is better because ___.”", tier2="Underline the zeros in 5,020 and 9,060.",
        watch="Using the column for 5,020 + 9,060. Response: “Thousands and tens only. Add them in your head.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ 6 + 3 = 9, so 6 hundreds + 3 hundreds = 9 hundreds.", steps="1. Say the fact: 6 + 3 = 9. 2. Name the unit. 3. Write 9 hundreds, then 9 thousands.",
        tell="“Say the unit: 9 what?”", ell="Frame: “6 hundreds + 3 hundreds = 9 hundreds.”", tier2="Place value counters.",
        watch="Writing 90 for 600 + 300. Response: “Hundreds plus hundreds make hundreds.”"),
    _gd(point="★ + 100 or − 100 changes only the hundreds digit: 4,250 and 4,050.", steps="1. Find the hundreds digit: 1. 2. + 100: 1 becomes 2. 3. − 100: 1 becomes 0.",
        tell="“Only the hundreds change.”", ell="Frame: “100 more than 4,150 is ___.”", tier2="Place value chart: add or take 1 hundred counter.",
        watch="Changing the tens (4,160). Response: “100 is 1 hundred. Which digit is the hundreds?”"),
    _gd(point="★ Column method: ones under ones, start with the ones. 11 ones: exchange 10 ones for 1 ten. 5,741.",
        steps="1. Ones: 5 + 6 = 11. Write 1, exchange 10 ones for 1 ten. 2. Tens: 2 + 1 + 1 = 4. 3. Hundreds: 4 + 3 = 7. 4. Thousands: 3 + 2 = 5.",
        tell="“Start with the ones. 10 ones? Exchange for 1 ten.”", ell="Point to each column heading as you add.", tier2="Column method tool, step by step.",
        watch="Starting with the thousands or not exchanging (5,731). Response: “5 + 6 = 11 ones. Exchange 10 ones for 1 ten.”"),
    _gd(point="★★ + 99 is + 100, then − 1: 2,460 − 1 = 2,459.", steps="1. Add 100: 2,460. 2. Subtract 1: 2,459. 3. Circle a.",
        tell="“Look out: 2,461 adjusts the wrong way.”", ell="Read the 4 choices aloud.", tier2="Draw the big jump and the small jump.",
        watch="Circling 2,461. Response: “You added 100, 1 too many. Take 1 away.”"),
    _gd(point="★★ Check each equation: round and adjust, and keep place value.", steps="1. Read one row. 2. Do it in your head. 3. Same: True. Not the same: False.",
        tell="“Check 4,826 + 300: which digit changes?”", ell="Teach True = right, False = not right. Frame: “It is false because ___.”",
        tier2="One row at a time; number line for each.", watch="Calling 4,826 + 300 = 41,126 true. Response: “800 + 300 = 1,100. That is 4,000 + 1,100 + 26: 5,126.”"),
    _gd(point="★★ Column subtraction: start with the ones; exchange 1 ten for 10 ones: 4,116.",
        steps="1. Ones: 4 − 8? Exchange 1 ten: 14 − 8 = 6. 2. Tens: 4 − 3 = 1. 3. Hundreds: 2 − 1 = 1. 4. Thousands: 6 − 2 = 4.",
        tell="“Top number minus bottom number in every column.”", ell="Frame: “I exchange 1 ten for 10 ones.”", tier2="Column method tool, step by step.",
        watch="Taking 4 from 8 (4,124). Response: “Always top minus bottom. 4 − 8? Exchange first.”"),
    _gd(point="★★★ Subtracting 1,000 takes away 1 too many, so add 1 back. Luay is not right.",
        steps="1. Try it: 5,241 − 999. 2. − 1,000 = 4,241. 3. Too much: + 1 = 4,242. 4. Write why.",
        tell="“Did 1,000 take away too much or too little?”", ell="Frame: “Luay is not right because ___.”", tier2="Draw both jumps on a number line.",
        watch="Agreeing with Luay. Response: “Check: 4,240 + 999 is not 5,241.”", reveals="Adjusts in the right direction."),
    _gd(point="★★★ 2 steps: 5,300 − 1,999 = 3,301 (− 2,000, + 1); then 3,301 + 3,000 = 6,301. QR 6,301.",
        steps="1. Step 1: spend, so subtract 1,999. 2. − 2,000, then + 1: 3,301. 3. Step 2: gets, so add 3,000. 4. Answer: QR 6,301.",
        tell="“Spend means subtract. Gets means add. Write each step on the grid.”", ell="Pre-teach spend and gets with gestures. Frame: “First ___. Then ___.”",
        tier2="Bar model for each step; friendly numbers first.", watch="Adding both amounts, or − 2,000 without the + 1 (QR 6,300). Response: “1,999 is 1 less than 2,000. Give 1 back.”",
        reveals="Uses round and adjust inside a word problem."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="7 + 3 = 10, so 7 ten thousands + 3 ten thousands = 10 ten thousands = 100,000.", reveals="Scales a known fact and keeps the unit.",
        ell="Read it aloud.", tier2="Allow a place value chart.", watch="Writing 10,000. Note it; reteach naming the unit."),
    _gd(point="− 1,000, then + 1: 2,724 + 1 = 2,725.", reveals="Rounds and adjusts in the right direction.", ell="Read it aloud. Point to the boxes.",
        tier2="Allow a number line.", watch="Writing 2,723 (subtracts 1 again). Note it; reteach the adjust."),
]): p["guide"] = g

add_intros(L,
    prereq=["In this problem we add 9 and 7.", "In this problem we find 1 less than 1,000.", "In this problem we break apart 8,030."],
    ido=["In this problem we use 8 + 4 = 12 for bigger numbers.", "In this problem we break apart to add.", "In this problem we add 99: round and adjust."],
    wedo=["In this problem we use 7 − 3 = 4 for bigger numbers.", "In this problem we break apart to subtract.",
          "In this problem we subtract 999: round and adjust.", "In this problem we choose mental or column."],
    youdo=["In this problem we use 6 + 3 = 9.", "In this problem we add and subtract 100.", "In this problem we add with the column method.",
           "In this problem we add 99 and choose the answer.", "In this problem we check if each equation is true.",
           "In this problem we subtract with the column method.", "In this problem we check Luay's idea and explain why.",
           "In this problem we solve a 2-step money problem."],
    exit=["In this problem we use 7 + 3 = 10.", "In this problem we subtract 999."])
C = ["TTh", "Th", "H", "T", "O"]
add_tools(L, "prereq", [[{"k": "tenframe", "count": 9, "count2": 7}], [{"k": "numberline", "from": 990, "to": 1000, "labels": [990, 999, 1000], "jumps": [[1000, 999, "− 1"]]}],
                        [PV("8030", C[1:]), {"k": "partwhole", "whole": 8030, "parts": [8000, 30]}]])
add_tools(L, "ido", [[PV("12000", C)], [{"k": "partwhole", "whole": 502, "parts": [500, 2]}, {"k": "partwhole", "whole": 305, "parts": [300, 5]}],
                     [NLJ(4368, 4468, ["+ 100", "− 1"], 4467)]])
add_tools(L, "wedo", [[PV("70000", C)], [{"k": "partwhole", "whole": 9070, "parts": [9000, 70]}],
                      [NLJ(3241, 2241, ["− 1,000", "+ 1"], 2242)], [COL("+", "2456", "1378")]])
add_tools(L, "youdo", [[PV("9000", C[1:])], [PV("4150", C[1:])], [COL("+", "3425", "2316", "manual")], [NLJ(2360, 2460, ["+ 100", "− 1"], 2459)],
                       [NLJ(5000, 4000, ["− 1,000", "+ 1"], 4001)], [COL("-", "6254", "2138", "manual")], [NLJ(5241, 4241, ["− 1,000", "+ 1"], 4242)],
                       [NLJ(5300, 3300, ["− 2,000", "+ 1"], 3301), {"k": "barmodel", "mode": "partwhole", "whole": 5300, "parts": [1999, "?"], "unit": "QR"}]])
add_tools(L, "exit", [[PV("100000", ["HTh"] + C)], [NLJ(3724, 2724, ["− 1,000", "+ 1"], 2725)]])
big_boxes(L)

# ---------- layout ----------
# Lines of 2 or 3 number sentences stay as sentence frames with boxes (not grid cells), so the sheet keeps the
# 2-step word problem (with its working grid) and the column calculations on its 5 pages.
for k, i in [("ido", 0), ("ido", 1), ("wedo", 0), ("wedo", 1), ("youdo", 0), ("youdo", 1), ("exit", 1)]:
    L[k][i]["calc"] = False
# The sheet keeps the first You Do of each star level: column addition (★), round and adjust choice (★★) and the
# 2-step word problem with its working grid (★★★). The rest go to Extra Practice.
L["youdo"] = [L["youdo"][i] for i in (2, 0, 1, 3, 4, 5, 7, 6)]


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


def _ra(a, b, rnd, adj, ans, op):
    """support card: round and adjust a ± b as a big jump to the round number and a small jump back."""
    big = f"{'+' if op == '+' else '−'} {rnd:,}"
    small = f"{'−' if adj < 0 else '+'} {abs(adj)}"
    return _sup([f"Build {a:,} with place value counters.", f"{'Add' if op == '+' else 'Take away'} {rnd:,} (easy: one digit changes).",
                 f"{b:,} is {abs(adj)} {'less' if b < rnd else 'more'} than {rnd:,}, so {'take' if adj < 0 else 'give'} {abs(adj)} {'away' if adj < 0 else 'back'}: {ans:,}."],
                [f"Number line: big jump {big} from {a:,}, then a small jump {small}.", f"Land on {ans:,}."],
                f"“{b:,} is close to {rnd:,}. We {'added' if op == '+' else 'took away'} {abs(adj)} too {'much' if op == '+' else 'many'}, so we {'take it away' if op == '+' else 'give it back'}.”",
                [NLJ(a, a + (rnd if op == '+' else -rnd), [big, small], ans), PV(f"{a}", ["Th", "H", "T", "O"])])


_add_support(L, {
    "prereq": [
        _sup(["Put 9 counters in a ten frame and 7 in a second.", "Move 1 to fill the first frame: 10.", "6 are left: 10 + 6 = 16."], ["Number line: 9, jump 1 to 10, jump 6 to 16."],
             "“Make 10 first.”", [{"k": "tenframe", "count": 9, "count2": 7}, {"k": "numberline", "from": 8, "to": 17, "labels": "all", "jumps": [[9, 10, "+1"], [10, 16, "+6"]]}]),
        _sup(["Build 1,000 with 1 thousands counter.", "Exchange it down to 9 hundreds, 9 tens, 10 ones.", "Take 1 one: 999."], ["Number line 990 to 1,000: jump back 1."],
             "“1 less: count back 1.”", [PV("1000", ["Th", "H", "T", "O"]), {"k": "numberline", "from": 990, "to": 1000, "labels": "all", "marks": [999]}]),
        _sup(["Build 8,030: 8 thousands counters and 3 tens counters.", "Split them: 8,000 and 30."], ["Part-whole model: 8,030 on top, 8,000 and 30 below."],
             "“8 thousands and 3 tens.”", [PV("8030", ["Th", "H", "T", "O"]), {"k": "partwhole", "whole": 8030, "parts": [8000, 30]}]),
    ],
    "ido": [
        _sup(["Put 8 ones counters and 4 ones counters: 12 ones.", "Do it again with hundreds counters: 12 hundreds = 1,200.", "Then thousands counters: 12 thousands = 12,000."],
             ["Place value chart: write 8 + 4 = 12 under the ones, the tens, the hundreds and the thousands."], "“Same fact, bigger unit. Say the unit.”",
             [PV("12000", ["TTh", "Th", "H", "T", "O"]), {"k": "tenframe", "count": 8, "count2": 4}]),
        _sup(["Build 502 and 305 with base 10.", "Put the hundreds together: 800. Put the ones together: 7.", "800 and 7: 807."],
             ["Two part-whole models: 502 = 500 + 2, 305 = 300 + 5.", "500 + 300 = 800. 2 + 5 = 7."], "“Break apart, add the parts, put them together.”",
             [{"k": "partwhole", "whole": 502, "parts": [500, 2]}, {"k": "partwhole", "whole": 305, "parts": [300, 5]}]),
        _ra(4368, 99, 100, -1, 4467, "+"),
    ],
    "wedo": [
        _sup(["Put 7 hundreds counters. Take 3: 4 hundreds = 400.", "Put 7 ten thousands counters. Take 3: 4 ten thousands = 40,000."],
             ["Place value chart: 7 − 3 = 4 in the hundreds, then in the ten thousands."], "“7 − 3 = 4. Say the unit.”", [PV("70000", ["TTh", "Th", "H", "T", "O"])]),
        _sup(["Build 9,070 with counters.", "Take 3 thousands: 6,000 left. Take 6 tens: 1 ten left.", "Read 6,010."],
             ["Part-whole: 9,070 = 9,000 + 70 and 3,060 = 3,000 + 60.", "9,000 − 3,000 = 6,000. 70 − 60 = 10."], "“Subtract the thousands, then the tens.”",
             [PV("9070", ["Th", "H", "T", "O"]), {"k": "partwhole", "whole": 9070, "parts": [9000, 70]}]),
        _ra(3241, 999, 1000, 1, 2242, "−"),
        _sup(["Build 5,020 and 9,060 with counters: only thousands and tens. Join them: 14,080.", "Build 2,456 and 1,378: the ones and tens need exchanges."],
             ["Underline the zeros in 5,020 and 9,060.", "Column method for 2,456 + 1,378: 3,834."], "“Easy parts: mental. Many exchanges: column.”",
             [PV("5020", ["Th", "H", "T", "O"]), COL("+", "2456", "1378")]),
    ],
    "youdo": [
        _sup(["Build 3,425 and 2,316 with counters in a Th H T O chart.", "Ones: 11: swap 10 ones for 1 ten.", "Count each column: 5,741."],
             ["Column method on squared paper: ones under ones."], "“Start with the ones. 10 ones make 1 ten.”", [COL("+", "3425", "2316"), PV("3425", ["Th", "H", "T", "O"])]),
        _sup(["6 hundreds counters and 3 hundreds counters: 9 hundreds.", "Do the same with thousands: 9 thousands."], ["Chart: 6 + 3 = 9 in the hundreds, then the thousands."],
             "“6 + 3 = 9. Say the unit.”", [PV("9000", ["Th", "H", "T", "O"])]),
        _sup(["Build 4,150.", "Add 1 hundreds counter: 4,250.", "Go back. Take 1 hundreds counter: 4,050."], ["Number line 4,000 to 4,300 in 100s: jump 100 each way from 4,150."],
             "“Only the hundreds change.”", [PV("4150", ["Th", "H", "T", "O"]), {"k": "numberline", "from": 4000, "to": 4300, "step": 100, "marks": [4050, 4150, 4250]}]),
        _ra(2360, 99, 100, -1, 2459, "+"),
        _sup(["Row 1: 5,000 − 1,000 = 4,000, give 1 back: 4,001. True.", "Row 2: build 4,826, add 3 hundreds: 5,126. False.", "Row 3: take 100, give 2 back: the same as − 98. True."],
             ["Number line for each row: a big jump, then a small jump."], "“Check each row in your head, then on the line.”",
             [NLJ(5000, 4000, ["− 1,000", "+ 1"], 4001), PV("4826", ["Th", "H", "T", "O"]), NLJ(8240, 8140, ["− 100", "+ 2"], 8142)]),
        _sup(["Build 6,254 with counters.", "Ones: 4 − 8? Swap 1 ten for 10 ones: 14 − 8 = 6.", "Take 3 tens, 1 hundred, 2 thousands. Read 4,116."],
             ["Column method on squared paper.", "Check: 4,116 + 2,138 = 6,254."], "“Top minus bottom. Exchange first.”", [COL("-", "6254", "2138"), PV("6254", ["Th", "H", "T", "O"])]),
        _sup(["Use QR notes: QR 5,300. Pay QR 2,000 (1 too much). Get QR 1 back: QR 3,301.", "Add QR 3,000: QR 6,301."],
             ["Number line: 5,300, jump − 2,000, jump + 1: 3,301. Then jump + 3,000: 6,301."], "“Spend: subtract. Gets: add. 1,999 is 1 less than 2,000.”",
             [NLJ(5300, 3300, ["− 2,000", "+ 1"], 3301), {"k": "barmodel", "mode": "partwhole", "whole": 5300, "parts": [1999, "?"], "unit": "QR", "answer": 3301}]),
        _ra(5241, 999, 1000, 1, 4242, "−"),
    ],
    "exit": [
        _sup(["7 ten thousands counters and 3 more: 10 ten thousands.", "Swap 10 ten thousands for 1 hundred thousand: 100,000."], ["Chart: 7 + 3 = 10 in the ten thousands."],
             "“7 + 3 = 10. 10 ten thousands is 100,000.”", [PV("100000", ["HTh", "TTh", "Th", "H", "T", "O"])]),
        _ra(3724, 999, 1000, 1, 2725, "−"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 8.", steps=["Think 10 × 8 = 80.", "Take away 1 eight: 72.", "Write 72."],
        point="9 eights is 1 eight less than 10 eights: 80 − 8 = 72.", ell="Frame: “9 × 8 = 72.”", tier2="Count in 8s on a multiplication chart.",
        watch="Writing 63 or 81. Response: “Count 9 groups of 8.”", tools=[{"k": "multchart", "hit": [9, 8]}],
        support=_sup(["Make 9 rows of 8 counters.", "10 rows would be 80. 1 row less: 72."], ["Draw a 9 by 8 array split after 5 rows: 40 + 32."],
                     "“1 eight less than 10 eights.”", [{"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find the value of the 7 in 47,215.", steps=["Write 47,215 in a place value chart.", "The 7 is in the thousands.", "Circle 7,000."],
        point="A digit's value depends on its place: 7 thousands is 7,000.", ell="Frame: “The 7 is worth 7,000.”", tier2="Name the places from the right.",
        watch="Circling 7. Response: “Which place is it in?”", tools=[PV("47215", ["TTh", "Th", "H", "T", "O"])],
        support=_sup(["Build 47,215 with counters.", "Count the counters in the thousands: 7. 7 thousands = 7,000."], ["Chart with the thousands column shaded."],
                     "“The place tells what the digit is worth.”", [PV("47215", ["TTh", "Th", "H", "T", "O"])])),
    _gd(intro="In this box we recall meters in 1 kilometer.", steps=["Kilo means 1,000.", "1 km = 1,000 m.", "Circle 1,000."],
        point="Kilo means 1,000, so 1 kilometer is 1,000 meters.", ell="Frame: “1 km is 1,000 m.”", tier2="Count 10 laps of a 100 m track.",
        watch="Circling 100. Response: “Kilo means 1,000.”", tools=[{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}],
        support=_sup(["Walk 100 m on the school track.", "10 of those walks is 1 km: 10 × 100 = 1,000 m."], ["Bar: 1 km on top, 10 parts of 100 m below."],
                     "“Kilo means 1,000.”", [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}])),
    _gd(intro="In this box we find the area of the rectangle.", steps=["Count the squares in 1 row: 6.", "There are 3 rows.", "3 × 6 = 18 squares."],
        point="Area counts the squares inside: 3 rows of 6 is 18.", ell="Frame: “The area is 18 squares.”", tier2="Touch and count each square.",
        watch="Counting only the squares on the edge (14). Response: “Count every square inside.”",
        tools=[{"k": "array", "rows": 3, "cols": 6, "showTotal": True}],
        support=_sup(["Cover the rectangle with 18 square tiles: 3 rows of 6.", "Count in 6s: 6, 12, 18."], ["Draw the rectangle on grid paper. Count in rows."],
                     "“Area is the squares inside.”", [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 5}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 8]}, {"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "8"}],
        [{"k": "pvchart", "digits": "47215", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 47215, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [47215]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [3, 6]}, {"k": "grid", "cols": 8, "rows": 5}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 9, "count2": 7}, {"k": "numberline", "from": 8, "to": 17, "labels": "all", "jumps": [[9, 10, "+1"], [10, 16, "+6"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 7], "answer": 16}],
        [{"k": "numberline", "from": 990, "to": 1000, "labels": [990, 999, 1000], "jumps": [[1000, 999, "− 1"]]}, {"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "pvchart", "digits": "8030", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 8000, "to": 9000, "step": 100, "labels": "ends", "marks": [8030]}, {"k": "partwhole", "whole": 8030, "parts": [8000, 30]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "12000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 8, "to": 12, "open": True, "jumps": [[8, 12, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 4], "answer": 12}],
        [{"k": "partwhole", "whole": 502, "parts": [500, 2]}, {"k": "numberline", "from": 502, "to": 807, "open": True, "jumps": [[502, 807, "+305"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [502, 305], "answer": 807}],
        [{"k": "numberline", "open": True, "from": 4358, "to": 4478, "jumps": [[4368, 4468, "+ 100"], [4468, 4467, "− 1"]], "labels": [4368, 4468, 4467]}, {"k": "partwhole", "whole": "?", "parts": [4368, 99], "answer": 4467}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4368, 99], "answer": 4467}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "70000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 4, "to": 7, "open": True, "jumps": [[7, 4, "−3"]]}, {"k": "partwhole", "whole": 7, "parts": [3, "?"], "answer": 4}],
        [{"k": "partwhole", "whole": 9070, "parts": [9000, 70]}, {"k": "numberline", "from": 6010, "to": 9070, "open": True, "jumps": [[9070, 6010, "−3060"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 9070, "parts": [3060, "?"], "answer": 6010}],
        [{"k": "numberline", "open": True, "from": 2231, "to": 3251, "jumps": [[3241, 2241, "− 1,000"], [2241, 2242, "+ 1"]], "labels": [3241, 2241, 2242]}, {"k": "partwhole", "whole": 3241, "parts": [999, "?"], "answer": 2242}, {"k": "barmodel", "mode": "partwhole", "whole": 3241, "parts": [999, "?"], "answer": 2242}],
        [{"k": "column", "op": "+", "a": "2456", "b": "1378", "mode": "steps"}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5020]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [2456, 1378], "answer": 3834}],
    ],
    "youdo": [
        [{"k": "column", "op": "+", "a": "3425", "b": "2316", "mode": "manual"}, {"k": "numberline", "from": 3425, "to": 5741, "open": True, "jumps": [[3425, 5741, "+2316"]]}, {"k": "partwhole", "whole": "?", "parts": [3425, 2316], "answer": 5741}],
        [{"k": "pvchart", "digits": "9000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 6, "to": 9, "open": True, "jumps": [[6, 9, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
        [{"k": "pvchart", "digits": "4150", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 4000, "to": 4300, "step": 100, "marks": [4050, 4150, 4250]}, {"k": "arrowcards", "n": 4150, "split": True}],
        [{"k": "numberline", "open": True, "from": 2350, "to": 2470, "jumps": [[2360, 2460, "+ 100"], [2460, 2459, "− 1"]], "labels": [2360, 2460, 2459]}, {"k": "partwhole", "whole": "?", "parts": [2360, 99], "answer": 2459}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [2360, 99], "answer": 2459}],
        [{"k": "numberline", "open": True, "from": 3990, "to": 5010, "jumps": [[5000, 4000, "− 1,000"], [4000, 4001, "+ 1"]], "labels": [5000, 4000, 4001]}, {"k": "pvchart", "digits": "4826", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "-", "a": "6254", "b": "2138", "mode": "manual"}, {"k": "numberline", "from": 4116, "to": 6254, "open": True, "jumps": [[6254, 4116, "−2138"]]}, {"k": "partwhole", "whole": 6254, "parts": [2138, "?"], "answer": 4116}],
        [{"k": "numberline", "open": True, "from": 3290, "to": 5310, "jumps": [[5300, 3300, "− 2,000"], [3300, 3301, "+ 1"]], "labels": [5300, 3300, 3301]}, {"k": "barmodel", "mode": "partwhole", "whole": 5300, "parts": [1999, "?"], "unit": "QR"}],
        [{"k": "numberline", "open": True, "from": 4231, "to": 5251, "jumps": [[5241, 4241, "− 1,000"], [4241, 4242, "+ 1"]], "labels": [5241, 4241, 4242]}, {"k": "pvchart", "digits": "5241", "cols": ["Th", "H", "T", "O"]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "100000", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 7, "to": 10, "open": True, "jumps": [[7, 10, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 3], "answer": 10}],
        [{"k": "numberline", "open": True, "from": 2714, "to": 3734, "jumps": [[3724, 2724, "− 1,000"], [2724, 2725, "+ 1"]], "labels": [3724, 2724, 2725]}, {"k": "partwhole", "whole": 3724, "parts": [999, "?"], "answer": 2725}, {"k": "barmodel", "mode": "partwhole", "whole": 3724, "parts": [999, "?"], "answer": 2725}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "digits": "47215", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "47215", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}]),
        ({"k": "areatiles", "cols": 8, "rows": 5}, {"k": "grid", "cols": 8, "rows": 5}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "9"}, {"k": "numberline", "from": 8, "to": 17, "labels": "all", "jumps": [[9, 10, "+1"], [10, 16, "+6"]]}),
        ({"k": "pvchart", "digits": "1000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 990, "to": 1000, "labels": "all", "marks": [999]}),
        ({"k": "pvchart", "digits": "8030", "cols": ["Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 8030, "parts": [8000, 30]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "12000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "12000", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ([{"k": "base10", "a": 502, "b": 305, "op": "+"}, {"k": "pvchart", "digits": "502"}], {"k": "partwhole", "whole": 502, "parts": [500, 2]}),
        ({"k": "pvchart", "digits": "4368", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 4358, "to": 4478, "jumps": [[4368, 4468, "+ 100"], [4468, 4467, "− 1"]], "labels": [4368, 4468, 4467]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "70000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "70000", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "9070", "cols": ["Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 9070, "parts": [9000, 70]}),
        ({"k": "pvchart", "digits": "3241", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 2231, "to": 3251, "jumps": [[3241, 2241, "− 1,000"], [2241, 2242, "+ 1"]], "labels": [3241, 2241, 2242]}),
        ({"k": "pvchart", "digits": "5020", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "+", "a": "2456", "b": "1378", "mode": "steps"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "3425", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "+", "a": "3425", "b": "2316", "mode": "steps"}),
        ({"k": "pvchart", "digits": "9000", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "9000", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "4150", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 4000, "to": 4300, "step": 100, "marks": [4050, 4150, 4250]}),
        ({"k": "pvchart", "digits": "2360", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 2350, "to": 2470, "jumps": [[2360, 2460, "+ 100"], [2460, 2459, "− 1"]], "labels": [2360, 2460, 2459]}),
        ({"k": "numberline", "open": True, "from": 3990, "to": 5010, "jumps": [[5000, 4000, "− 1,000"], [4000, 4001, "+ 1"]], "labels": [5000, 4000, 4001]}, {"k": "numberline", "open": True, "from": 3990, "to": 5010, "jumps": [[5000, 4000, "− 1,000"], [4000, 4001, "+ 1"]], "labels": [5000, 4000, 4001]}),
        ({"k": "pvchart", "digits": "6254", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "-", "a": "6254", "b": "2138", "mode": "steps"}),
        ({"k": "numberline", "open": True, "from": 3290, "to": 5310, "jumps": [[5300, 3300, "− 2,000"], [3300, 3301, "+ 1"]], "labels": [5300, 3300, 3301]}, {"k": "numberline", "open": True, "from": 3290, "to": 5310, "jumps": [[5300, 3300, "− 2,000"], [3300, 3301, "+ 1"]], "labels": [5300, 3300, 3301]}),
        ({"k": "pvchart", "digits": "5241", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 4231, "to": 5251, "jumps": [[5241, 4241, "− 1,000"], [4241, 4242, "+ 1"]], "labels": [5241, 4241, 4242]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "100000", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "100000", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "3724", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 2714, "to": 3734, "jumps": [[3724, 2724, "− 1,000"], [2724, 2725, "+ 1"]], "labels": [3724, 2724, 2725]}),
    ],
})
# ---- end best tools ----
