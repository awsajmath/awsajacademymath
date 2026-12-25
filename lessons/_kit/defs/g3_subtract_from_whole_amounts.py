"""G3 · Subtract from whole amounts.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py):
one bar per whole with the parts taken away crossed out, pies, a fraction number line counting back, and
stacked-fraction equations with write-in boxes."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._yb04 import gd as _gd, upgrade, W, vis, fr, big  # noqa: E402  (24 Nov design: intro, steps and tools added below)
from defs._g3_fractions import cbar, pwf, fnl, eqm, col, row, says, pies, M, COLS

E = lambda *items, fs=34: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)
MINUS = "−"
BL = [COLS[1]]
WR = lambda s: s.replace("<svg ", '<svg data-write="1" ', 1)   # students cross out on it


def wb(d, wholes, take, h=40, w=330):
    """`wholes` full bars of d parts, the last `take` parts crossed out."""
    return cbar(d, [wholes * d], cross=take, cols=BL, h=h, w=w, gap=10)


def in_whole(d, name, k=1):
    return f'<div class="vis">{E(str(k), "=", (None, d), fs=30)}</div>'


L = dict(
    id="G3_Subtract_from_whole_amounts", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Subtract from whole amounts",
    ican="I can subtract a fraction from a whole number.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 14",
    prereq=[
        dict(q=f'1 whole = how many fifths? {E("1", "=", (None, 5), fs=30)}', a="5/5", slide="1 whole = ___ fifths"),
        dict(q=f'{E((8, 8), MINUS, (2, 8), "=", (None, 8), fs=28)}', a="6/8", slide="8/8 − 2/8 = ___"),
        dict(q=f'How many wholes? {E((8, 4), "=", "box", fs=30)}', a="2 (8 quarters = 2 wholes)", slide="8/4 = ___ wholes"),
    ],
    intro=dict(
        vocab=[("whole", "one complete amount"), ("improper fraction", "numerator the same as or greater than the denominator"), ("left", "what is still there")],
        svg=pic(wb(8, 2, 7), E("2", MINUS, (7, 8), "=", M(1, 1, 8))),
        rule="Change each whole into parts (1 = 8/8). Then cross out the fraction.",
        stem="There are ___ eighths in 1 whole, so there are ___ eighths in ___ wholes.",
    ),
    ido=[
        dict(prompt="Find 1 − 3/10.", svg=pic(wb(10, 1, 3), E("1", MINUS, (3, 10), "=", (None, 10))), work=in_whole(10, "tenths"), a="1 = 10/10. 10/10 − 3/10 = 7/10",
             notes="SAY: '1 whole is 10 tenths. 1 = 10/10.' Cross out 3 tenths. Count what is left: 7 tenths. SAY: 'First there was 1. Then 3/10 was subtracted. Now there is 7/10 remaining.'"),
        dict(prompt="Find 2 − 3/5. Draw one bar for each whole.", svg=pic(wb(5, 2, 3), E("2", MINUS, (3, 5), "=", M(None, None, 5))), work="", a="2 = 10/5. 2 − 3/5 = 1 2/5",
             notes="SAY: 'There are 5 fifths in 1 whole, so 10 fifths in 2 wholes.' Cross out 3 fifths on the second bar. ASK: 'How many whole bars are left?' (1). 'And fifths?' (2). Write 1 2/5."),
        dict(prompt="Find 2 − 10/8. 10/8 is more than 1 whole!", svg=pic(wb(8, 2, 10), E("2", MINUS, (10, 8), "=", (None, 8))), work="", a="6/8",
             notes="THINK ALOUD: '10/8 is more than 1 whole. Cross out one whole bar (8/8), then 2 more eighths.' Count what is left: 6 eighths. SAY: '2 − 10/8 = 6/8.'"),
    ],
    wedo=[
        dict(prompt="Find 1 − 5/8.", svg=pic(wb(8, 1, 5), E("1", MINUS, (5, 8), "=", (None, None))), work="", a="3/8",
             notes="Partners: A says '1 = 8/8', B crosses out 5 and counts: 3/8."),
        dict(prompt="Find 3 − 5/3.", svg=pic(wb(3, 3, 5, h=36), E("3", MINUS, (5, 3), "=", (None, 3), "=", M(None, None, 3), fs=30)), work="", a="4/3 = 1 1/3",
             notes="ASK: 'Is 5/3 more than 1 whole?' (Yes.) Cross out one whole bar and 2 more thirds. Count: 1 whole and 1 third left. Write 4/3 = 1 1/3."),
        dict(prompt="Hamad says 3 − 2/5 = 1/5. Circle Yes or No.", svg=says("Hamad", ["3", MINUS, (2, 5), "=", (1, 5)], w=300, fs=30),
             work=yes_no() + f'<p class="frame">3 − 2/5 = {BOX}</p>', a="No. 3 = 15/5, so 3 − 2/5 = 13/5 = 2 3/5. Hamad used 3 fifths, not 3 wholes.",
             notes="ASK: 'Is the 3 three fifths or three wholes?' Draw 3 bars. SAY: '3 is 3 wholes = 15 fifths. Cross out 2 fifths: 2 3/5.'"),
        dict(wide=True, prompt="2 − ? = 1 5/8. Count back from 2 to find the missing fraction.", svg=row(fnl(8, 1, lo=1, start=8, jump=-3, w=440, fs=24, marks={5: M(1, 5, 8)}), E("2", MINUS, (None, None), "=", M(1, 5, 8)), gap=30),
             work="", a="3/8",
             notes="SAY: 'Start at 2. Count back in eighths until you reach 1 5/8: 1 7/8, 1 6/8, 1 5/8. That is 3 jumps: 3/8.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1 − 2/3.", svg=pic(wb(3, 1, 2), E("1", MINUS, (2, 3), "=", (None, None))), work="", a="1/3"),
        dict(stars=1, prompt="Find 2 − 2/3.", svg=pic(wb(3, 2, 2), E("2", MINUS, (2, 3), "=", M(None, None, None))), work="", a="1 1/3"),
        dict(stars=1, prompt="Find 2 − 5/7.", svg=pic(wb(7, 2, 5), E("2", MINUS, (5, 7), "=", M(None, None, None))), work="", a="1 2/7"),
        dict(stars=2, prompt="Find 4 − 5/7.", svg=E("4", MINUS, (5, 7), "=", M(None, None, 7)), work=in_whole(7, "sevenths", 4), a="4 = 28/7. 4 − 5/7 = 3 2/7"),
        dict(stars=2, prompt="Find 3 − 8/5.", svg=pic(wb(5, 3, 8, h=34), E("3", MINUS, (8, 5), "=", M(None, None, 5), fs=30)), work="", a="1 2/5 (7/5)"),
        dict(stars=2, prompt="Aisha has 4 pies. Aisha gives 5/8 of a pie to Mo. Find the pie Aisha has left.", svg=WR(pies(8, 32, r=34, gap=12)),
             work=f'<div class="vis">{E(M(None, None, 8), "pies", fs=30)}</div>', a="3 whole pies and 3/8 (3 3/8)"),
        dict(stars=3, prompt="Talal has 4 liters of juice. Talal pours 3/4 of a liter into each of 3 pitchers. Find the juice left.",
             svg=WR(wb(4, 4, 0, h=30, w=300)), work=f'<p class="frame">{BOX} liters are left.</p>', a="3/4 + 3/4 + 3/4 = 9/4 = 2 1/4 liters poured. 4 − 2 1/4 = 1 3/4 liters left"),
        dict(stars=3, prompt="Find the missing fraction.", svg=E("4", MINUS, (None, None), "=", M(3, 3, 8)), work="", a="5/8"),
    ],
    exit=[
        dict(wide=True, prompt="Find 2 − 5/8. Draw on the bars if it helps.", svg=pic(cbar(8, [], n=2, h=32, w=300, gap=10, write=True), E("2", MINUS, (5, 8), "=", M(None, None, 8), fs=30)), work="", a="1 3/8"),
        dict(wide=True, prompt="Find the missing fraction: 3 − ? = 2 3/10.", svg=E("3", MINUS, (None, None), "=", M(2, 3, 10)), work="", a="7/10"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 14 · Subtract from whole amounts"
L["guide_url"] = "https://drive.google.com/file/d/1txmRh-sNSCWAAdUCr4eBw5gnmQA26Y0l/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A whole number can be rewritten as a fraction with the same denominator (1 = 8/8, 2 = 16/8), so you can subtract a fraction from it: “There are ___ ___ in 1 whole, so there are ___ ___ in ___ wholes.”</p>
<div class="dnm"><b>Do not miss:</b> in 4 − 3/4 the 4 means 4 wholes (16/4), not 4 quarters. Answer 3 1/4, not 1/4.</div>
<h4>Key model</h4><p>Bar model split into equal parts: one bar per whole.</p>
<h4>Avoid</h4><p>Subtracting the numerator from the whole number; leaving an improper answer.</p>""",
    "Warm-up": "",  # set by upgrade() below
    "Check": """<h4>Prerequisite check</h4><ul><li>1 whole = 5/5.</li><li>8/8 − 2/8 = 6/8.</li><li>8/4 = 2 wholes.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say “1 = 8/8”, stay here. Run the instructional assistant pre-teach: shade 6/6 = 1 whole, then 8/4 = 2 wholes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = one complete amount</li><li><b>improper fraction</b> = numerator bigger than denominator</li><li><b>remaining</b> = what is left</li></ul>
<h4>Teacher words</h4><ul><li>“How many parts are in 1 whole? So 1 = what fraction?”</li><li>“Draw one bar for each whole number.”</li><li>“Is the fraction bigger than 1 whole? Then exchange a whole bar first.”</li><li>“How many wholes and how many parts are left?”</li></ul>
<h4>Routine</h4><p>Read it, draw bars, cross off parts, say “First there was ___. Then ___ was subtracted. Now there is ___ remaining.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Rewrite 1 whole as n/n.</li><li>1 − a fraction: 10/10 − 3/10.</li><li>From more than 1: one bar per whole (2 − 3/5).</li><li>A fraction bigger than 1: cross out a whole bar first (2 − 10/8).</li></ol>
<h4>Watch for</h4><ul><li><b>Forgetting the wholes (2 − 2/3 = 1/3):</b> “Show 2 bars. How many wholes are left?”</li><li><b>One bar for 2 − 10/8:</b> “10/8 is more than 1 whole. Draw a second bar.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the whole as a fraction; partner B crosses out and counts; swap.</p>
<h4>Watch for</h4><ul><li><b>3 − 2/5 = 1/5 (Hamad):</b> “3 is 3 wholes = 15/5.”</li><li><b>Counting the wrong way on the number line:</b> start at 2, count back in eighths.</li></ul>
<h4>If stuck</h4><p>Start with a fraction equal to 1 whole (8/8 − 2/8), and a smaller denominator.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: rewrite a whole as n/n, subtract with a bar, write a mixed number. Leave the word problems and missing fractions until single-whole subtraction is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 − 5/8 = 1 3/8. Shows: subtracting from more than 1; a mixed-number answer.</li><li>3 − 7/10 = 2 3/10. Shows: counting back to find the missing part.</li></ul>
<h4>Show call</h4><p>Ahmed's 4 − 3/4 = 1/4. “Why is Ahmed wrong?” (4 = 16/4, so 3 1/4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ eighths in 1 whole, so there are ___ eighths in ___ wholes.”</p><h4>Support</h4><p>Fraction strips: one strip per whole.</p>""",
}
L["learn_guide"] = _gd(point="Turn each whole into equal parts first, then take the fraction away.", ell="Pre-teach: whole, improper fraction, remaining. Stem: “First there was ___. Then ___ was subtracted. Now there is ___ remaining.”",
                       student="“There are 8 eighths in 1 whole, so there are 16 eighths in 2 wholes.”", tier2="Model before procedure: fold or cross a whole strip into parts before writing.")
for p, g in zip(L["prereq"], [
    _gd(point="1 whole = n/n.", say="“How many fifths make 1 whole?”",
        ell="Frame: “1 whole is ___ fifths.” Gesture a circle for “whole”.",
        tier2="Fold a strip into 5.",
        watch="Writing 1/5. Response: “Count all the fifths in the whole strip.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (6/6 = 1, 8/4 = 2)."),
    _gd(point="Subtract same-denominator fractions (Step 13).", say="“Cross off 2 eighths. How many are left?”",
        ell="Say it in unit words: “8 eighths minus 2 eighths is 6 eighths.” Students echo.",
        tier2="Cross out 2 parts on an eighths strip and count the rest.",
        watch="Writing 6/0. Response: “The parts are still eighths. Keep the 8.”"),
    _gd(point="An improper fraction can be whole numbers: 8/4 = 2.", say="“4 quarters make 1 whole. How many wholes in 8 quarters?”",
        ell="Frame: “8 quarters is ___ wholes.”",
        tier2="Two full bars of 4 parts.",
        watch="Writing 4 or 1/2. Response: “Fill a bar with 4 quarters. How many bars do 8 fill?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="1 − a fraction: 1 = 10/10.", say="“1 whole is 10 tenths.”", student="“First there was 1. Then 3/10 was subtracted. Now there is 7/10 remaining.”",
        ell="Pre-teach “remaining” = what is left. Students echo the full stem.",
        tier2="Give a tenths strip; students cross out 3 pieces and count what is left.",
        watch="Writing 2/10 (subtracting 1 from 3). Response: “Change the 1 into tenths first.”"),
    _gd(point="One bar per whole; the answer is a mixed number.", say="“10 fifths in 2 wholes. Cross out 3.”",
        ell="Frame: “There are 5 fifths in 1 whole, so there are ___ fifths in 2 wholes.”",
        tier2="Students lay two strips and cross out on the second.",
        watch="Writing 2/5 (dropping the whole). Response: “Is the first bar still there? Write the 1.”"),
    _gd(point="A fraction bigger than 1: cross out a whole bar first.", say="“10/8 is 1 whole and 2 eighths.”",
        ell="Teach “more than 1 whole”: top bigger than bottom. Gesture a full bar, then two fingers.",
        tier2="Cross out the whole first bar, then 2 eighths on the second bar.",
        watch="Only one bar drawn. Response: “10 eighths will not fit in one bar. Use two.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="1 = 8/8, then subtract.", say="“How many eighths in 1 whole?”",
        ell="Partners say “1 = 8/8” together.",
        tier2="Cross out 5 parts on a real eighths strip.",
        watch="Writing 4/8 (5 − 1). Response: “1 is 8 eighths. 8 − 5 is…?”"),
    _gd(point="Fraction bigger than 1 whole: exchange a whole.", say="“Is 5/3 more than 1?”",
        ell="Frame: “4/3 is the same as 1 and ___ third.”",
        tier2="Three thirds strips: cross out one full strip, then 2 thirds on the next.",
        watch="Leaving 4/3 without the mixed number. Response: “How many wholes are in 4/3?”"),
    _gd(point="Spot the error: 3 means 3 wholes.", student="“Hamad is wrong. 3 is 15 fifths. 3 − 2/5 = 2 3/5.”",
        ell="Frame: “Hamad is not correct because 3 is 3 ___.”",
        tier2="Draw 3 fifths bars and cross out 2 fifths on the last one.",
        watch="Agreeing with Hamad. Response: “Is the 3 three fifths or three wholes?”",
        reveals="Understands the whole number as wholes."),
    _gd(point="Missing fraction: count back from 2 to 1 5/8.", say="“Start at 2. How many eighths back?”",
        ell="Teach “count back” with a hand jumping left. Students say each jump: “1 7/8, 1 6/8, 1 5/8.”",
        tier2="Tally each jump on the number line as you count back.",
        watch="Counting up from 0. Response: “Start at 2 and jump back.”",
        stuck="Use bars: 2 bars, cross out until 1 5/8 is left."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="1 − a fraction.",
        steps="1. Change the whole: “1 = 3/3.” 2. Cross out 2 thirds. 3. 3 − 2 = 1. 4. Write 1/3.",
        tell="“Change the 1 into thirds before you take away.”",
        ell="Frame: “First there was 1. Then 2/3 was subtracted. Now there is ___ remaining.”",
        tier2="Say “1 = 3/3” first.",
        watch="Writing 1/1 or 0. Response: “How many thirds are left on the bar?”"),
    _gd(point="2 − a fraction: one whole bar stays.",
        steps="1. Draw or look at 2 bars. 2. Cross out 2 thirds on the second bar. 3. 1 whole bar stays. 4. 1 third is left: 1 1/3.",
        tell="“Take the thirds from one bar only. The other bar stays whole.”",
        ell="Frame: “There is ___ whole bar and ___ third left.”",
        tier2="Cover the first bar with a card while you cross out on the second.",
        watch="Writing 1/3 (forgetting the whole). Response: “Is the first bar still there? Write the 1.”"),
    _gd(point="2 − a fraction.",
        steps="1. Use 2 bars of sevenths. 2. Cross out 5 sevenths on the second bar. 3. 1 whole bar stays. 4. 2 sevenths left: 1 2/7.",
        tell="“Look out: one whole bar stays. Write it in your answer.”",
        ell="Say it in unit words: “2 minus 5 sevenths is 1 and 2 sevenths.”",
        tier2="Count the parts left on the second bar with a finger.",
        watch="Writing 3/7. Response: “What about the first bar?”"),
    _gd(point="★★ 4 = 28/7, then subtract.",
        steps="1. “4 = 28/7.” 2. 28/7 − 5/7 = 23/7. 3. Or: keep 3 wholes, 1 − 5/7 = 2/7. 4. Write 3 2/7.",
        tell="“There are no bars. Change 4 into sevenths, or keep 3 wholes and break the last one.”",
        ell="Frame: “There are 7 sevenths in 1 whole, so there are ___ sevenths in 4 wholes.”",
        tier2="Draw 4 bars if needed.",
        watch="Writing 1 2/7 (treating 4 as 2). Response: “How many wholes did you start with?”",
        reveals="Converts several wholes."),
    _gd(point="★★ 8/5 is more than 1: cross a whole bar first.",
        steps="1. 8/5 = 1 whole and 3/5. 2. Cross out one whole bar. 3. Cross out 3 fifths on the next bar. 4. Count what is left: 1 2/5.",
        tell="“8/5 is more than one bar. Cross out a whole bar first.”",
        ell="Frame: “8/5 is 1 whole and ___ fifths.”",
        tier2="Count each crossed-out fifth aloud, up to 8.",
        watch="Writing 2 3/5 (only taking 3/5). Response: “Did you take all 8 fifths?”",
        reveals="Exchanges a whole."),
    _gd(point="★★ Pies: one pie is cut into eighths.",
        steps="1. 4 pies − 5/8. 2. Cut one pie into 8 eighths. 3. Take 5 eighths: 3 eighths left. 4. 3 whole pies and 3/8.",
        tell="“Aisha only cuts one pie. The other pies stay whole.”",
        ell="Pre-teach “gives” = takes away from Aisha. Frame: “Aisha has ___ whole pies and ___ eighths left.”",
        tier2="Cross out 5 eighths on the last pie.",
        watch="Writing 3/8 (losing the whole pies). Response: “How many pies did nobody touch?”",
        reveals="Applies it to a story."),
    _gd(point="★★★ Two steps: 3 pitchers of 3/4 = 9/4 = 2 1/4; 4 − 2 1/4.",
        steps="1. Find what is poured: 3/4 + 3/4 + 3/4 = 9/4. 2. 9/4 = 2 1/4 liters. 3. 4 − 2 1/4. 4. 1 3/4 liters left.",
        tell="“There are two steps. First find how much is poured, then take it from 4.”",
        ell="Pre-teach “pours”, “pitcher”, “each” and “liters”. Frame: “___ liters are left.”",
        tier2="Use the 4 bars: cross out 9 quarters.",
        watch="Doing 4 − 3/4 only (one pitcher). Response: “How many pitchers? Pour into all 3.”",
        reveals="Plans two steps. Skip if overloaded."),
    _gd(point="★★★ Missing fraction: 4 − 5/8 = 3 3/8.",
        steps="1. Start at 4. 2. Count back to 3 3/8. 3. 4 to 3 7/8 is 1 eighth … to 3 3/8 is 5 eighths. 4. Missing: 5/8.",
        tell="“The answer is given. Find how much was taken away to get there.”",
        ell="Frame: “4 minus ___ is 3 3/8.”",
        tier2="Draw the last whole as a bar of 8 and shade 3; count the unshaded parts.",
        watch="Writing 3/8 (copying the fraction). Response: “Check: 4 − 3/8 is 3 5/8. Is that right?”",
        reveals="Counts back to a whole."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Subtract from 2; write a mixed number.",
        ell="Read the task aloud once; point to “bars”.",
        tier2="Students may draw on the bars; no adult prompting.",
        watch="Writing 3/8 or 2 3/8. Note who drops or keeps too many wholes.",
        reveals="Students who write 3/8 dropped the whole."),
    _gd(point="Missing fraction: count back from 3.",
        ell="Read it aloud once; point to “missing”.",
        tier2="No adult prompting.",
        watch="Writing 3/10 (copying) or 1 7/10. Note who cannot count back to the whole.",
        reveals="Counts back to find the part: 7/10."),
]): p["guide"] = g


# ---------- 24 Nov design (year batch yb04): spaced 4-box warm-up, student line, intro, steps and tools on every note ----------
from lessons import money_svg  # noqa: E402
PENT = svg._svg(150, 130, '<polygon points="75,8 142,58 116,122 34,122 8,58" fill="#d9ecf9" stroke="#222" stroke-width="3"/>')
FB = lambda d, sh, bars: {"k": "fractionbar", "den": d, "shaded": sh, "bars": bars}
NLF = lambda lo, hi, d: {"k": "numberline", "from": lo, "to": hi, "den": d}
upgrade(L, warm4=[
    W(big("81 − 46 ="), "35", "81 − 46 = ___", "Add and subtract", "fluency", calc=True),
    W(f'Write the multiplication.{vis(svg.dot_array(3, 6, r=11, gap=30))}{fr(f"3 × 6 = {BOX}")}', "18", "3 rows of 6: 3 × 6 = ___", "Multiply", "last month"),
    W(f'Count the sides.{vis(PENT)}{fr(f"{BOX} sides")}',
      "5 sides", "How many sides does a pentagon have?", "Shapes", "last term"),
    W(f'Write the total.{vis(money_svg([5], [25], grade="Grade 3"))}{fr(f"QR {BOX} and {BOX} dh")}', "QR 5 and 25 dh", "A QR 5 note and a 25 dh coin. Total = QR ___ and ___ dh",
      "Money", "last term"),
], student_intro="In this lesson we will subtract a fraction from a whole number. We change the wholes into equal parts first.",
   warm_tier2="Read the boxes aloud. Have a 100 square, counters, shape cards, and play QR notes and coins.",
   learn=dict(intro="In this lesson we will subtract fractions from whole amounts."),
   extra={
    "prereq": [
        dict(intro="In this problem we write 1 whole in fifths.", steps=["1 whole has 5 equal parts.", "Write 5/5."], tools=[FB(5, 5, 1)]),
        dict(intro="In this problem we subtract 2/8 from 8/8.", steps=["Same denominator.", "8 − 2 = 6.", "Write 6/8."], tools=[FB(8, 8, 1)]),
        dict(intro="In this problem we find the wholes in 8/4.", steps=["4 quarters fill 1 whole.", "8 quarters fill 2 wholes.", "Write 2."], tools=[FB(4, 8, 2)]),
    ],
    "ido": [
        dict(intro="In this problem we find 1 − 3/10.", steps=["1 whole = 10/10.", "Cross out 3 tenths.", "Count what is left: 7/10."], tools=[FB(10, 10, 1), NLF(0, 1, 10)]),
        dict(intro="In this problem we find 2 − 3/5.", steps=["2 wholes = 10 fifths.", "Cross out 3 fifths on the second bar.", "1 whole and 2 fifths left: 1 2/5."], tools=[FB(5, 10, 2), NLF(0, 2, 5)]),
        dict(intro="In this problem we find 2 − 10/8.", steps=["10/8 is 1 whole and 2/8.", "Cross out 1 whole bar.", "Cross out 2 more eighths.", "6/8 left."], tools=[FB(8, 16, 2)]),
    ],
    "wedo": [
        dict(intro="In this problem we find 1 − 5/8.", steps=["1 = 8/8.", "Cross out 5 eighths.", "3/8 left."], tools=[FB(8, 8, 1)]),
        dict(intro="In this problem we find 3 − 5/3.", steps=["5/3 is 1 whole and 2/3.", "Cross out 1 whole and 2 thirds.", "4/3 = 1 1/3 left."], tools=[FB(3, 9, 3)]),
        dict(intro="In this problem we check Hamad: 3 − 2/5 = 1/5.", steps=["The 3 is 3 wholes: 15/5.", "15/5 − 2/5 = 13/5.", "13/5 = 2 3/5. Hamad is not correct."], tools=[FB(5, 15, 3)]),
        dict(intro="In this problem we count back from 2 to 1 5/8.", steps=["Start at 2.", "Count back in eighths: 1 7/8, 1 6/8, 1 5/8.", "3 jumps: 3/8."], tools=[NLF(1, 2, 8)]),
    ],
    "youdo": [
        dict(intro="In this problem we find 1 − 2/3.", tools=[FB(3, 3, 1)]),
        dict(intro="In this problem we find 2 − 2/3.", tools=[FB(3, 6, 2)]),
        dict(intro="In this problem we find 2 − 5/7.", tools=[FB(7, 14, 2)]),
        dict(intro="In this problem we find 4 − 5/7.", tools=[FB(7, 28, 4)]),
        dict(intro="In this problem we find 3 − 8/5.", tools=[FB(5, 15, 3)]),
        dict(intro="In this problem we find the pie Aisha has left.", tools=[{"k": "fractioncircles", "den": 8, "shaded": 32}, FB(8, 32, 4)]),
        dict(intro="In this problem we find the juice Talal has left.", tools=[FB(4, 16, 4), NLF(0, 4, 4)]),
        dict(intro="In this problem we find the missing fraction: 4 − ? = 3 3/8.", tools=[NLF(3, 4, 8)]),
    ],
    "exit": [
        dict(intro="In this problem we find 2 − 5/8.", steps=["2 = 16/8.", "Cross out 5 eighths.", "1 3/8 left."], tools=[FB(8, 16, 2)]),
        dict(intro="In this problem we find the missing fraction: 3 − ? = 2 3/10.", steps=["Start at 3.", "Count back to 2 3/10.", "7 tenths: 7/10."], tools=[NLF(2, 3, 10)]),
    ],
})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: I Do 2 is taught on the slides only too)
L["ido"][1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wsub, ARR, MON, SH, FB, NL  # noqa: E402

PLU = {3: "thirds", 4: "quarters", 5: "fifths", 7: "sevenths", 8: "eighths", 10: "tenths"}


def mn(t, d):
    w, r = divmod(t, d)
    return (f"{w} {r}/{d}" if r else f"{w}") if w else f"{r}/{d}"


def wsubf(w, k, d, extra=None):
    """support card: w wholes − k/d."""
    t = w * d - k
    return S([f"Take {w} whole strip{'s' if w > 1 else ''}. Cut {'each' if w > 1 else 'it'} into {d} {PLU[d]}: {w * d}/{d}.", f"Take away {k} {PLU[d]}.", f"Count what is left: {t}/{d} = {mn(t, d)}."],
             [f"Draw {w} bar{'s' if w > 1 else ''} in {PLU[d]}. Cross out {k} parts from the end.", f"Count the parts left: {mn(t, d)}."], f"“{w} whole{'s' if w > 1 else ''} is {w * d} {PLU[d]}.”",
             [FB(d, w * d, bars=w), NL(0, w, den=d, labels="all", marks=[f"{t}/{d}"])], extra)


def miss(w, d, start):
    """support card: w − ? = start (a mixed number given as total parts)."""
    k = w * d - start
    return S([f"Make a floor line from {w - 1} to {w} in {PLU[d]}.", f"Stand on {w}. Jump back until you reach {mn(start, d)}.", f"Count the jumps: {k}/{d}."],
             [f"Draw the line. Mark {w} and {mn(start, d)}.", "Count the jumps between them."], "“Count back from the whole number.”", [NL(w - 1, w, den=d, labels="all", marks=[f"{start}/{d}"])])


done(L, warm=[
    wsub(81, 46),
    W("In this box we multiply 3 rows of 6.", ["Count the rows: 3.", "Each row has 6.", "3 × 6 = 18."],
      "Equal rows show multiplication.", "Frame: “3 rows of 6 is ___.”", "Make 3 rows of 6 counters.",
      "Writing 9 (3 + 6). Response: “3 rows of 6. Count in 6s.”", [ARR(3, 6, showTotal=True)],
      S(["Make 3 rows of 6 counters.", "Count in 6s: 6, 12, 18."], ["Draw a 3 by 6 array.", "Write 6 by each row. Add."], "“3 rows of 6 is 18.”", [ARR(3, 6, showTotal=True)])),
    W("In this box we count the sides of a pentagon.", ["Put a finger on one side.", "Count each side as you go around: 5.", "5 sides."],
      "A pentagon has 5 straight sides.", "Frame: “A pentagon has ___ sides.”", "Make a pentagon with 5 straws.",
      "Counting a side twice. Response: “Put a dot on the side you start on.”", [SH("pentagon")],
      S(["Make a pentagon with 5 straws.", "Count the straws: 5."], ["Draw a pentagon. Check off each side.", "5 tick marks."], "“Penta means 5.”", [SH("pentagon")])),
    W("In this box we count a QR 5 note and a 25 dh coin.", ["The note is QR 5.", "The coin is 25 dh.", "QR 5 and 25 dh."],
      "Notes are riyals. Coins are dirhams.", "Frame: “QR ___ and ___ dh.”", "Give a play QR 5 note and a 25 dh coin.",
      "Writing 30. Response: “Riyals and dirhams are different. Write each one.”", [MON([5], [25])],
      S(["Lay the note and the coin.", "Say the note: QR 5. Say the coin: 25 dh."], ["Draw the note and the coin.", "Write QR 5 and 25 dh."], "“Note first, then coins.”", [MON([5], [25])])),
], sup={
    "prereq": [
        S(["Fold a strip into 5 equal parts.", "All 5 fifths fill the whole."], ["Draw a bar in 5 parts. Shade all 5.", "5/5 = 1."], "“5 fifths make 1 whole.”", [FB(5, 5)]),
        S(["Fold a strip into 8 parts. Shade all 8.", "Cross out 2: 6 eighths left."], ["Draw a bar in 8 parts. Cross out 2.", "6/8 are left."], "“Take eighths from eighths.”", [FB(8, 8)]),
        S(["Shade 8 quarters on quarter strips.", "4 quarters fill 1 strip. 8 quarters fill 2 strips."], ["Draw 2 bars in quarters. Shade all 8 parts.", "8/4 = 2."], "“4 quarters make 1 whole.”", [FB(4, 8, bars=2)]),
    ],
    "ido": [wsubf(1, 3, 10), wsubf(2, 3, 5), wsubf(2, 10, 8, "10/8 is 1 whole and 2 eighths, so take away more than 1 bar.")],
    "wedo": [
        wsubf(1, 5, 8), wsubf(3, 5, 3),
        wsubf(3, 2, 5, "Hamad took 2 fifths from 3 fifths. 3 is 3 wholes, not 3 fifths."),
        miss(2, 8, 13),
    ],
    "youdo": [
        wsubf(1, 2, 3), wsubf(2, 2, 3), wsubf(2, 5, 7), wsubf(4, 5, 7), wsubf(3, 8, 5),
        S(["Make 4 paper pies. Cut 1 pie into 8 slices.", "Give away 5 slices: 3 slices are left from that pie.", "3 whole pies and 3/8 of a pie."], ["Draw 4 circles. Split 1 into 8. Cross out 5 parts.", "Count: 3 3/8."],
          "“Cut 1 whole into eighths. Take away 5 eighths.”", [{"k": "fractioncircles", "den": 8, "shaded": 32}, FB(8, 32, bars=4)]),
        S(["Fill 4 liter pitchers (strips cut into quarters).", "Pour 3/4 three times: 9 quarters = 2 1/4 liters.", "Count the quarters left: 7 = 1 3/4 liters."], ["Draw 4 bars in quarters. Cross out 3 quarters, 3 times.", "Count the parts left."],
          "“First find what is poured. Then take it from 4.”", [FB(4, 16, bars=4), NL(0, 4, den=4, labels="all", marks=["9/4"])]),
        miss(4, 8, 27),
    ],
    "exit": [wsubf(2, 5, 8), miss(3, 10, 23)],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Subtracting fractions from wholes is Grade 4 (4.NF.B.3a)."
