"""G3 · Understand improper fractions.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 6 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: rows of whole bars of the same length (every
part counted across the wholes), blank bars to shade, and a double number line: two separate lines lined up, wholes and
mixed numbers on the top line, quarters on the bottom line, dashed links between equal points (Tim, 24 Nov: the words
must match the picture)."""
from lessons import SBOX, BOX, choices, _gd
from defs._w09_g3g4 import M, nl, xeq, cards2, bubble, row, col, R, C1, C2, C3, _t, ORANGE
from defs._g4_fractions_b import fbars
from defs._g4_fractions import _tok, _tok_w
import svg


def dnl(d=4, hi=2, w=560, fs=30, hit=5, gap=130):
    """A double number line: two separate lines, the same length, one above the other, lined up at every point.
    Top line: wholes and mixed numbers (0, 1, 1 1/4, 2). Bottom line: the fractions in d-ths (0/4 ... 8/4).
    Dashed links join the points that are equal (each whole, and the point `hit`, drawn in orange)."""
    n, x0 = hi * d, 40
    X = lambda i: x0 + w * i / n
    y1 = fs * 2.4 + 12           # top line (labels above it)
    y2 = y1 + gap                # bottom line (labels below it)
    b = ""
    for y in (y1, y2):
        b += f'<line x1="{x0 - 16}" y1="{y}" x2="{X(n) + 16}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        big = i % d == 0
        for y in (y1, y2):
            b += f'<line x1="{X(i):.1f}" y1="{y - (16 if big else 11)}" x2="{X(i):.1f}" y2="{y + (16 if big else 11)}" stroke="#222" stroke-width="{3 if big else 2}"/>'
        if big or i == hit:
            col = ORANGE if i == hit else "#8a9099"
            b += f'<line x1="{X(i):.1f}" y1="{y1 + 20}" x2="{X(i):.1f}" y2="{y2 - 20}" stroke="{col}" stroke-width="{3 if i == hit else 2}" stroke-dasharray="7 6"/>'
        # top: wholes, and the mixed number at hit
        if big:
            b += _t(X(i), y1 - 26, i // d, fs + 4)
        elif i == hit:
            tk = M(i // d, i % d, d)
            b += _tok(X(i) - _tok_w(tk, fs) / 2, y1 - 22 - fs * 1.15, tk, fs)
        # bottom: every point in d-ths
        tk = (i, d)
        b += _tok(X(i) - _tok_w(tk, fs * .8) / 2, y2 + 22 + fs * .92, tk, fs * .8)
    if hit is not None:
        b += f'<circle cx="{X(hit):.1f}" cy="{y1}" r="8" fill="{ORANGE}"/><circle cx="{X(hit):.1f}" cy="{y2}" r="8" fill="{ORANGE}"/>'
    H = y2 + 30 + fs * 2.2
    return svg._svg(round(X(n) + 40), round(H), b)

B = lambda rows, unit=110, h=50, write=False: fbars(rows, unit=unit, h=h, gap=12, fs=30, bgap=10, write=write)
W = lambda n, d: xeq([(n, d), "=", "box", "wholes" if n != d else "whole"], fs=36, write=True)

from lessons import notes_svg
import svg

L = dict(
    id="G3_Understand_improper_fractions", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Understand improper fractions",
    ican="I can count equal parts past 1 whole and name an improper fraction.",
    ccss="3.NF.A.1, 3.NF.A.3.C",
    wrm="WRM Year 4 · Spring Block 3 · Step 6",
    warm_domains=["Data", "Add and subtract", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'Class vote: dates 9, figs 6. How many more chose dates?<p class="big">{SBOX}</p>', a="3", slide="Class vote: dates 9, figs 6. How many more chose dates?"),
             high=dict(q=f'Class vote: red 7, blue 5, green 8. How many votes in all?<p class="big">{SBOX}</p>', a="20", slide="Class vote: red 7, blue 5, green 8. How many votes in all?")),
        dict(low=dict(q=f'<p class="big">57 + 26 = {SBOX}</p>', a="83", slide="57 + 26 = ___"),
             high=dict(q=f'<p class="big">506 − 248 = {SBOX}</p>', a="258", slide="506 − 248 = ___")),
        dict(low=dict(q=f'<p class="big">2 × 9 = {SBOX}</p>', a="18", slide="2 × 9 = ___"),
             high=dict(q=f'<p class="big">9 × 6 = {SBOX}</p>', a="54", slide="9 × 6 = ___")),
        dict(low=dict(q=f'Write how many dirhams.{notes_svg([1])}<p class="big">QR 1 = {BOX} dirhams</p>', a="100 dirhams", slide="QR 1 = ___ dirhams"),
             high=dict(q=f'QR 1 − 35 dirhams.<p class="big">{BOX} dirhams</p>', a="65 dirhams", slide="QR 1 − 35 dirhams = ___ dirhams")),
    ],
    prereq=[
        dict(q=f'Count the thirds in 1 whole. {B([R(3, 3, lab=None)], unit=180, h=40)}<p class="frame">{SBOX} thirds</p>', a="3", slide="Count the thirds in 1 whole."),
        dict(q=f'Complete.<div class="vis">{col(xeq([(4, 4), "=", "box"], fs=48, write=True), xeq(["whole"], fs=34), gap=0)}</div>', a="1 whole", slide="Complete."),
        dict(q=f'Count in quarters.<div class="vis">{col(xeq([(1, 4), ",", (2, 4), ","], fs=40), xeq([(None, 4), ",", (None, 4)], fs=40, write=True), gap=6)}</div>', a="3/4, 4/4", slide="Count in quarters."),
    ],
    intro=dict(
        vocab=[("improper fraction", "the numerator is the same as or greater than the denominator"), ("numerator", "the top number: how many parts"),
               ("denominator", "the bottom number: equal parts in 1 whole")],
        svg=col(B([R(3, 9, nb=3)], unit=120), xeq([(9, 3), "=", "3 wholes"], fs=36), gap=8),
        rule="Count ALL the equal parts. When the numerator is the same as or greater than the denominator, the fraction is 1 whole or more.",
        stem="There are ___ thirds in 1 whole, so there are ___ thirds in ___ wholes.",
    ),
    ido=[
        dict(prompt="Find how many wholes.", svg=col(B([R(4, 4, nb=1), R(4, 8, nb=2), R(4, 12, nb=3)], unit=120, h=50), W(12, 4), gap=8), a="12/4 = 3 wholes",
             notes="SAY: 'There are 4 quarters in 1 whole.' Count all the parts: 4, 8, 12. 'So there are 12 quarters in 3 wholes.' DEFINE: 'The numerator is greater than the denominator. This is an improper fraction.'"),
        dict(prompt="All 3 wholes. What is the same? What is different?", svg=B([R(3, 9, nb=3), R(5, 15, nb=3, fill=C2), R(10, 30, nb=3, fill=C3)], unit=130, h=44),
             a="All equal 3 wholes. The parts are different sizes: thirds, fifths, tenths.",
             notes="ASK: 'What is the same?' (3 whole bars.) 'What is different?' (The number of parts.) SAY: '9/3, 15/5 and 30/10 are all 3 wholes. The denominator is the parts in ONE whole, not the number of wholes.'"),
        dict(wide=True, prompt="Find 5/4 on the double number line.",
             svg=dnl(),
             a="5/4 = 1 1/4",
             notes="SAY: 'Two number lines, lined up. Wholes and mixed numbers on the top line. Quarters on the bottom line.' Count on in quarters on the bottom line from 0: 1/4, 2/4, 3/4, 4/4 (= 1), 5/4. Follow the dashed line up: '5/4 is the same point as 1 1/4.'"),
    ],
    wedo=[
        dict(prompt="There are 3 thirds in 1 whole. Find the thirds in 4 wholes.", svg=B([R(3, 12, nb=4, lab=None)], unit=100, h=50),
             work=f'<p class="frame">{BOX} thirds</p>', a="12 thirds: 12/3", multistep=False,
             notes="Partners count the parts in each whole: 3, 6, 9, 12. Both say the stem. ASK: 'How do we write 12 thirds?' (12/3.)"),
        dict(prompt="Write the improper fraction shown.", svg=B([R(2, 5, nb=3, lab="box"), R(4, 9, nb=3, fill=C2, lab="box")], unit=110, h=48, write=True),
             a="5/2 and 9/4",
             notes="ASK: 'How many parts in 1 whole?' That is the denominator. 'Count all the shaded parts.' That is the numerator. Halves: 5/2. Quarters: 9/4."),
        dict(wide=True, prompt="Jassim says, “If 6/6 is 1, then 7/6 is 2.” Do you agree?", svg=nl(6, 0, 2, w=660, fs=24, marks={i: (i, 6) for i in range(1, 13) if i != 6}),
             work=choices(["Agree", "Disagree"]) + f'<p class="frame">7/6 = 1 and {BOX}</p>', a="Disagree. 7/6 is 1 and 1/6, not 2.",
             notes="Point to 6/6 (= 1), then 1 more jump: 7/6. ASK: 'Is that 2?' (No.) SAY: 'One more part is not one more whole.' 12/6 = 2."),
        dict(prompt="Jaber says, “There are 2 improper fractions.” Is Jaber right?", svg=cards2([(8, 13), (7, 4), (1, 7), (26, 9), (5, 5)], fs=34, write=False, ch=100),
             work=choices(["Yes", "No"]) + f'<p class="frame">There are {BOX} improper fractions.</p>', a="No. There are 3: 7/4, 26/9 and 5/5.",
             notes="ASK for each card: 'Is the numerator the same as or greater than the denominator?' Stop at 5/5: 'Same as counts. 5/5 is 1 whole: improper.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=col(row(B([R(4, 4, nb=1, lab=None)], unit=110, h=56), W(4, 4), gap=20), row(B([R(4, 8, nb=2, lab=None)], unit=110, h=56), W(8, 4), gap=20), gap=14), a="4/4 = 1 whole, 8/4 = 2 wholes"),
        dict(stars=1, prompt="Find how many wholes.", svg=col(row(W(12, 2), W(12, 4), gap=30), W(12, 6), gap=10), a="6, 3, 2"),
        dict(stars=1, prompt="Write the improper fraction shown.", svg=B([R(3, 8, nb=3, lab="box"), R(5, 12, nb=3, fill=C2, lab="box")], unit=110, h=48, write=True),
             a="8/3 and 12/5"),
        dict(stars=2, prompt="Shade the bars to show each fraction.", svg=B([R(3, 0, nb=2, lab=(5, 3)), R(5, 0, nb=2, lab=(8, 5))], unit=140, h=50, write=True),
             a="5/3: 1 whole and 2 thirds. 8/5: 1 whole and 3 fifths."),
        dict(stars=2, wide=True, prompt="Complete the number line.", svg=nl(3, 0, 3, w=600, fs=30, top={3: "1", 6: "2", 9: "3"}, marks={1: (1, 3), 2: (2, 3), 5: (5, 3)}, boxes={3, 4, 6, 9}),
             a="3/3, 4/3, 6/3, 9/3"),
        dict(stars=2, prompt="Find how many wholes.", svg=col(row(W(15, 3), W(15, 5), gap=30), W(20, 10), gap=10), a="5, 3, 2"),
        dict(stars=3, prompt="Dhiyab says the bars show 3 2/3. Khadija says they show 11/3. Circle who is right.", svg=B([R(3, 11, nb=4, lab=None)], unit=90, h=50),
             work=choices(["Dhiyab", "Khadija", "Both"]), a="Both. 11/3 = 3 2/3."),
        dict(stars=3, prompt="Circle the 2 fractions that make this true.", svg=col(xeq(["1", "&lt;", "box", "&lt;", "3"], fs=40, write=False), cards2([(5, 6), (13, 6), (20, 6), (17, 6)], fs=40, write=True, ch=110), gap=12),
             work="", a="13/6 and 17/6 (between 6/6 and 18/6)"),
    ],
    exit=[
        dict(wide=True, prompt="There are 4 quarters in 1 whole. Find the quarters in 3 wholes.", svg=B([R(4, 12, nb=3, lab=None)], unit=130, h=56),
             work=f'<p class="frame">{BOX} quarters</p>', multistep=False,
             a="12 quarters: 12/4"),
        dict(wide=True, work="", prompt="Circle the improper fractions.", svg=cards2([(3, 5), (5, 5), (7, 4), (2, 9)], fs=36, write=True, ch=104),
             a="5/5 and 7/4"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 6 · Understand improper fractions"
L["guide_url"] = "https://drive.google.com/file/d/1f_tt9_UznJqSj7LtqWLOulYCwCFN95H4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An improper fraction has a numerator the same as or greater than the denominator, so it is 1 whole or more: “There are ___ thirds in 1 whole, so there are ___ thirds in ___ wholes.”</p>
<div class="dnm"><b>Do not miss:</b> “greater than OR equal to”: 5/5 is improper too. The denominator is the parts in ONE whole, not the number of wholes.</div>
<h4>Key model</h4><p>Equal parts across whole bars, then a double number line: two lines lined up, wholes and mixed numbers on the top line, quarters on the bottom line.</p>
<h4>Avoid</h4><p>A formal conversion rule (next steps). Build it from the picture.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, money, fractions, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Thirds in 1 whole: 3.</li><li>n/n = 1 whole: 4/4 = 1.</li><li>Count in unit fractions: 1/4, 2/4, 3/4, 4/4.</li></ul>
<div class="dnm"><b>Gate:</b> if n/n = 1 whole is not secure, stay here. Run the instructional assistant pre-teach: count in thirds and fifths on a line to 3/3 and 5/5.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>improper fraction</b> = the numerator is the same as or greater than the denominator</li><li><b>numerator</b> = the top number: how many parts</li><li><b>denominator</b> = the bottom number: equal parts in 1 whole</li></ul>
<h4>Teacher words</h4><ul><li>“How many thirds in 1 whole? In 2 wholes?”</li><li>“Count all the equal parts across the wholes.”</li><li>“Is the numerator the same as or greater than the denominator? Then it is improper.”</li></ul>
<h4>Routine</h4><p>Read it, shade or count the parts, say the stem, write it, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4/4 = 1, 8/4 = 2, 12/4 = 3.</li><li>Same wholes, different parts: 9/3, 15/5, 30/10.</li><li>Between wholes: the double number line (two lines lined up), 5/4 = 1 1/4.</li></ol>
<h4>Watch for</h4><ul><li><b>“Fractions can't be bigger than 1”:</b> shade 2 wholes in thirds: “6/3 is more than 1.”</li><li><b>Denominator = number of wholes:</b> “Denominator = parts in ONE whole.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the parts in 1 whole, partner B counts all the shaded parts; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Jassim (7/6 = 2):</b> “One more part is not one more whole. Count on the line.”</li><li><b>Jaber (misses 5/5):</b> “Same as counts too.”</li></ul>
<h4>If stuck</h4><p>Thirds only. Forced choice: “improper or not?” before “how do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and a number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count parts across wholes, name the improper fraction, n/n = 1 whole. Leave the ★★★ problems until thirds and quarters are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>12 quarters = 12/4. Shows: counts parts across wholes.</li><li>5/5 and 7/4. Shows: recognizes improper, including n/n.</li></ul>
<h4>Show call</h4><p>“1 &lt; ___ &lt; 2: which of 4/3, 7/3, 5/3 fit?” (4/3 and 5/3.) “How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ thirds in 1 whole, so there are ___ thirds in ___ wholes.” “It is improper because the numerator is the same as or greater than the denominator.”</p><h4>Support</h4><p>Fraction strips and a 0 to 3 number line.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have play QR 1 notes and dirham coins, fraction strips and counters.")
L["learn_guide"] = _gd(point="Count every equal part across the wholes. Numerator the same as or greater than the denominator: 1 whole or more.",
                       ell="Pre-teach 3 words: improper fraction, numerator, denominator. Point to the top number and the bottom number.",
                       student="“There are ___ thirds in 1 whole, so there are ___ thirds in ___ wholes.” Rehearse: choral, partner, alone.",
                       tier2="Shade past 1 whole on real strips so “more than 1” is seen, not told.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the thirds in 1 whole.",
        steps=["Touch each equal part.", "Count the parts: 1, 2, 3.", "Say: “There are 3 thirds in 1 whole.”"],
        tools=[{"k": "fractionbar", "den": 3, "shaded": 3, "bars": 1, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "den": 3}],
        point="The whole has 3 equal parts, so 3 thirds make 1 whole. The denominator tells the parts in 1 whole.", say="“How many equal parts in this whole?”",
        ell="Frame: “There are 3 thirds in 1 whole.”", tier2="Touch and count each part.",
        watch="Saying 1 (one bar). Response: “Count the parts, not the bars.”"),
    _gd(intro="In this problem we find how many wholes 4/4 is.",
        steps=["Look at the denominator: 4 parts in 1 whole.", "Look at the numerator: 4 parts.", "All 4 parts make 1 whole."],
        tools=[{"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "marks": [1]}],
        point="4/4 means all 4 of the 4 equal parts, so the whole bar is shaded: 1 whole.", say="“4 out of 4 quarters. Is the whole shaded?”",
        ell="Chorus: “4 quarters is 1 whole.”", tier2="Shade 4/4 of a strip.",
        watch="Writing 4. Response: “All 4 parts make one whole: 1.”",
        stuck="Gate: if n/n = 1 is not secure, run the instructional assistant pre-teach before the lesson."),
    _gd(intro="In this problem we count in quarters.",
        steps=["Read 1/4, 2/4.", "The denominator stays 4.", "Count on the numerator: 3/4, 4/4."],
        tools=[{"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": [0, 0.25, 0.5], "marks": [{"at": 0.75, "show": "?"}, {"at": 1, "show": "?"}], "answers": ["3/4", "4/4"]}, {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}],
        point="Each step adds 1 more quarter, so only the numerator counts on. The parts stay quarters.", say="“1 quarter, 2 quarters, 3 quarters…”",
        ell="Choral count with a clap on each quarter.", tier2="Count jumps along a 0 to 1 line with a finger.",
        watch="Writing 4/5 for the next one. Response: “The denominator stays 4. Only the numerator counts on.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count quarters. We find how many wholes.",
        steps=["Count the parts in 1 whole: 4.", "Count all the equal parts: 4, 8, 12.", "Write the improper fraction: 12/4.", "Count the wholes: 12/4 = 3 wholes."],
        tools=[{"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4}],
        point="Each whole has 4 quarters, so 3 wholes have 4 + 4 + 4 = 12 quarters: 12/4 = 3 wholes.", say="“There are 4 quarters in 1 whole, so…?”",
        student="“There are 4 quarters in 1 whole, so there are 12 quarters in 3 wholes.”",
        ell="Point to each whole as you say “1 whole, 2 wholes, 3 wholes”.", tier2="Count on in 4s: 4, 8, 12.",
        watch="Saying 12/4 = 12 wholes. Response: “How many full bars? 3.”"),
    _gd(intro="In this problem we compare 3 fractions. All are 3 wholes.",
        steps=["Count the wholes in each row: 3.", "Count the parts in 1 whole: 3, 5, 10.", "Say: “9/3, 15/5 and 30/10 are all 3 wholes.”"],
        tools=[{"k": "fractionbar", "den": 3, "shaded": 9, "bars": 3, "label": "9/3"}, {"k": "fractionbar", "den": 5, "shaded": 15, "bars": 3, "label": "15/5"}, {"k": "fractionbar", "den": 10, "shaded": 30, "bars": 3, "label": "30/10"}],
        point="Each row is 3 whole bars, so all 3 fractions are 3 wholes. The wholes are cut into different numbers of equal parts, so the numerators and denominators are different.", say="“What is the same? What is different?”",
        student="“9/3, 15/5 and 30/10 are all equal to 3 wholes.”",
        ell="Frame: “___ is the same. ___ is different.”", tier2="Lay 3 whole strips beside each row.",
        watch="Reading 30/10 as 30 wholes. Response: “Denominator = parts in ONE whole. Count the bars.”"),
    _gd(intro="In this problem we find 5/4 on the double number line.",
        steps=["Count in quarters on the bottom line from 0.", "Stop at 4/4: 1 whole.", "Count on 1 more quarter: 5/4.", "Look up: 1 1/4 is the same point."],
        tools=[{"k": "numberline", "from": 0, "to": 2, "den": 4, "marks": [{"at": 1.25, "show": "?"}], "answer": "1 1/4"}, {"k": "fractionbar", "den": 4, "shaded": 5, "bars": 2}],
        point="The 2 lines are lined up, so a point has 2 names: 5/4 is 4 quarters (1 whole) and 1 more quarter, 1 1/4.", say="“Count on in quarters. Look up.”",
        student="“5/4 is the same as 1 1/4.”",
        ell="Point: top line = wholes and mixed numbers, bottom line = quarters.", tier2="Count the jumps aloud with a finger from 0.",
        watch="Counting tick marks from 1. Response: “Count jumps from 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count the thirds in 4 wholes.",
        steps=["Count the parts in 1 whole: 3.", "Count all the parts: 3, 6, 9, 12.", "Say the stem: “so there are 12 thirds in 4 wholes.”", "Write 12/3."],
        tools=[{"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 3}],
        point="Each whole has 3 thirds, so 4 wholes have 3 + 3 + 3 + 3 = 12 thirds: 12/3.", say="“3, 6, 9, 12.”", student="“There are 12 thirds in 4 wholes.”",
        ell="Partners say the stem together.", tier2="Count on in 3s with fingers.",
        watch="Writing 4/3. Response: “4 is the wholes. Count the parts.”"),
    _gd(intro="In this problem we write the improper fraction for each picture.",
        steps=["Count the parts in 1 whole: the denominator.", "Count all the shaded parts: the numerator.", "Halves: write 5/2.", "Quarters: write 9/4."],
        tools=[{"k": "fractionbar", "den": 2, "shaded": 5, "bars": 3, "label": "5/2"}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3, "label": "9/4"}],
        point="The denominator is the parts in 1 whole bar. The numerator counts every shaded part, in all the bars.", say="“Denominator: parts in 1 whole. Numerator: all shaded parts.”", student="“5 halves: 5/2.”",
        ell="Frame: “There are ___ shaded parts. Each whole has ___.”", tier2="Number the shaded parts as you count.",
        watch="Writing 5/6 (all parts as the denominator). Response: “The denominator is parts in ONE whole.”"),
    _gd(intro="In this problem we check Jassim. Jassim says 7/6 is 2.",
        steps=["Find 6/6 on the number line: 1 whole.", "Count on 1 more sixth: 7/6.", "7/6 is 1 and 1/6, not 2.", "Circle Disagree."],
        tools=[{"k": "fractionbar", "den": 6, "shaded": 7, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 6}],
        point="6/6 is 1 whole. 7/6 is only 1 more sixth, not 1 more whole. 2 wholes is 12/6.", say="“Is 7/6 at 2?”", student="“I disagree. 7/6 is 1 and 1/6.”",
        ell="Thumbs up or down. Frame: “I disagree because ___.”", tier2="Hop on the line from 6/6 one jump.",
        watch="Agreeing with Jassim. Response: “Count on the line: 7/6 is only 1 jump past 1.”"),
    _gd(intro="In this problem we check Jaber. Jaber says there are 2 improper fractions.",
        steps=["Read each fraction.", "Is the numerator the same as or greater than the denominator?", "Yes: it is an improper fraction.", "Count them: 3. Circle No."],
        tools=[{"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2, "label": "7/4"}, {"k": "fractionbar", "den": 5, "shaded": 5, "bars": 1, "label": "5/5"}],
        point="Improper means the numerator is the same as or greater than the denominator, so the fraction is 1 whole or more. 5/5 is 1 whole, so it is improper too.", say="“Is the numerator the same as or greater than the denominator?”", student="“There are 3: 7/4, 26/9 and 5/5.”",
        ell="Forced choice per card: “improper or not?”", tier2="Tick or cross each card.",
        watch="Leaving out 5/5. Response: “Greater than OR equal to. 5/5 = 1, still improper.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the wholes for 4/4 and 8/4.",
        steps=["Count the bars that are full.", "4/4: 1 whole.", "8/4: 2 wholes."],
        tools=[{"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1, "label": "4/4"}, {"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2, "label": "8/4"}],
        point="4 quarters fill 1 bar, so 4/4 = 1 whole. 8 quarters fill 2 bars, so 8/4 = 2 wholes.",
        tell="“Count the bars, not the parts.”", ell="Frame: “8 quarters is ___ wholes.”",
        tier2="Point to each bar: 1 whole, 2 wholes.", watch="Writing 8. Response: “How many bars?”"),
    _gd(intro="In this problem we find the wholes for 12/2, 12/4 and 12/6.",
        steps=["Look at the denominator: the parts in 1 whole.", "Count in the denominator to 12.", "Write the wholes: 6, 3, 2."],
        tools=[{"k": "fractionbar", "den": 2, "shaded": 12, "bars": 6, "label": "12/2"}, {"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3, "label": "12/4"}, {"k": "fractionbar", "den": 6, "shaded": 12, "bars": 2, "label": "12/6"}],
        point="The denominator is the parts in 1 whole, so count groups of that size: 12 halves is 6 groups of 2, so 6 wholes.",
        tell="“12 halves: count in 2s to 12.”", ell="Frame: “There are 2 halves in 1 whole, so ___.”",
        tier2="Use counters: groups of 2 from 12.", watch="Writing 12 every time. Response: “Count in the denominator.”"),
    _gd(intro="In this problem we write the improper fraction for each picture.",
        steps=["Count the parts in 1 whole: the denominator.", "Count all the shaded parts: the numerator.", "Write 8/3 and 12/5."],
        tools=[{"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3, "label": "8/3"}, {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3, "label": "12/5"}],
        point="Thirds: each bar has 3 parts, so the denominator is 3. 8 parts are shaded, so 8/3.",
        tell="“Count the shaded parts in every bar.”", ell="Frame: “There are ___ shaded thirds.”",
        tier2="Number the shaded parts.", watch="Writing 8/9. Response: “Denominator = parts in ONE bar.”"),
    _gd(intro="In this problem we shade bars to show 5/3 and 8/5.",
        steps=["Look at the denominator: parts in 1 whole.", "Shade 1 whole bar first.", "Shade the rest in the next bar.", "Count the shaded parts: 5, then 8."],
        tools=[{"k": "fractionbar", "den": 3, "shaded": "?", "bars": 2, "answer": 5, "label": "5/3"}, {"k": "fractionbar", "den": 5, "shaded": "?", "bars": 2, "answer": 8, "label": "8/5"}],
        point="5/3 is more than 3/3, so it fills 1 whole bar and 2 thirds of the next bar.",
        tell="“5/3: fill one bar first, then 2 more.”", ell="Frame: “I shaded 1 whole and ___.”",
        tier2="Count as you shade: 1, 2, 3, 4, 5.", watch="Shading 5 of 6 parts across both bars evenly. Response: “Fill the first bar.”"),
    _gd(intro="In this problem we fill the gaps on the number line in thirds.",
        steps=["Count in thirds from 0.", "The denominator is always 3.", "Write each missing fraction: 3/3, 4/3, 6/3, 9/3.", "Check: 3/3 is at 1 whole."],
        tools=[{"k": "numberline", "from": 0, "to": 3, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 9, "bars": 3}],
        point="Each jump is 1 third, so after 3/3 (1 whole) we keep counting: 4/3, 5/3, 6/3.",
        tell="“The denominator is always 3. Count on the numerator.”", ell="Chorus the count: 1 third, 2 thirds…",
        tier2="Count jumps with a finger.", watch="Writing 1 under 3/3. Response: “Write it as thirds: 3/3.”"),
    _gd(intro="In this problem we find the wholes for 15/3, 15/5 and 20/10.",
        steps=["Look at the denominator: the parts in 1 whole.", "Count in the denominator to the numerator.", "Write the wholes: 5, 3, 2."],
        tools=[{"k": "fractionbar", "den": 3, "shaded": 15, "bars": 5, "label": "15/3"}, {"k": "fractionbar", "den": 5, "shaded": 15, "bars": 3, "label": "15/5"}, {"k": "fractionbar", "den": 10, "shaded": 20, "bars": 2, "label": "20/10"}],
        point="Count groups the size of the denominator: 15 thirds is 5 groups of 3, so 5 wholes.",
        tell="“15/3: how many 3s in 15?”", ell="Frame: “There are ___ fifths in 1 whole, so ___.”",
        tier2="Count in 3s, 5s, 10s on fingers.", watch="Writing 15/5 = 5. Response: “Count in 5s to 15: 3.”"),
    _gd(intro="In this problem we check Dhiyab and Khadija. Dhiyab says 3 2/3. Khadija says 11/3.",
        steps=["Count all the thirds: 11/3.", "Count the full bars: 3 wholes.", "Count the thirds left: 2/3.", "Both are right: 11/3 = 3 2/3."],
        tools=[{"k": "fractionbar", "den": 3, "shaded": 11, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 3}],
        point="3 full bars and 2 thirds is 3 2/3. Counting every third gives 11/3. Same parts, 2 names.", student="“Both. 11/3 = 3 2/3.”",
        tell="“Can one picture have two names?”", ell="Frame: “They are both right because ___.”",
        tier2="Count the parts, then the bars.", watch="Choosing only one. Response: “Count it both ways.”",
        reveals="Links improper and mixed forms."),
    _gd(intro="In this problem we find fractions between 1 and 3.",
        steps=["Write 1 whole as sixths: 6/6.", "Write 3 wholes as sixths: 18/6.", "Find numerators between 6 and 18.", "Circle 13/6 and 17/6."],
        tools=[{"k": "numberline", "from": 0, "to": 4, "den": 6, "marks": [1, 3]}, {"k": "fractionbar", "den": 6, "shaded": 18, "bars": 3}],
        point="1 = 6/6 and 3 = 18/6, so a fraction in sixths between them has a numerator between 6 and 18.", student="“13/6 and 17/6, because 1 = 6/6 and 3 = 18/6.”",
        tell="“Write 1 and 3 as sixths first.”", ell="Frame: “___ is between 1 and 3.”",
        tier2="Use a 0 to 4 line in sixths.", watch="Choosing 20/6. Response: “18/6 = 3. Is 20/6 less than 3?”",
        reveals="Uses n/n to set the range."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count the quarters in 3 wholes.",
        steps=["Count the parts in 1 whole: 4.", "Count all the quarters: 12.", "Write 12/4."],
        tools=[{"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4}],
        point="Each whole has 4 quarters, so 3 wholes have 12 quarters: 12/4.", ell="Read the stem aloud. Frame: “There are ___ quarters.”",
        tier2="Allow counting the parts in the picture.", watch="Writing 3/4. Response: “Count all the quarters.”",
        reveals="Counts parts across wholes: 12/4."),
    _gd(intro="In this problem we find the improper fractions.",
        steps=["Read each fraction.", "Is the numerator the same as or greater than the denominator?", "Circle each improper fraction."],
        tools=[{"k": "fractionbar", "den": 5, "shaded": 5, "bars": 1, "label": "5/5"}, {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2, "label": "7/4"}],
        point="A fraction is improper when the numerator is the same as or greater than the denominator: 5/5 and 7/4.", ell="Frame: “It is improper because ___.”",
        tier2="Forced choice per card.", watch="Missing 5/5. Response: “Same as counts.”",
        reveals="Knows the full rule: same as or greater than."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q='<p class="big">57 + 26 =</p>', a="83", slide="57 + 26 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Write how many dirhams.<div class="vis">{notes_svg([1], w=150, h=78)}</div><p class="frame">QR 1 = {BOX} dirhams</p>', a="100 dirhams",
         slide="QR 1 = ___ dirhams", strand="Money", when="last term", calc=False),
    dict(q=f'Circle the <b>greater</b> fraction.{B([R(6, 2, nb=1, lab=(2, 6)), R(6, 5, nb=1, fill=C2, lab=(5, 6))], unit=120, h=40)}', a="5/6",
         slide="Circle the greater fraction.", strand="Fractions", when="last week", calc=False),
    dict(q=f'Write the multiplication for the array.<div class="vis">{svg.dot_array(3, 4, r=13, gap=36)}</div><p class="frame">{BOX} × {BOX} = 12</p>', a="3 × 4 = 12 (or 4 × 3 = 12)",
         slide="Write the multiplication: ___ × ___ = 12", strand="Multiply", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will count equal parts past 1 whole. We will name improper fractions."

# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
SP = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
FB = lambda d, k, bars: {"k": "fractionbar", "den": d, "shaded": k, "bars": bars}
_PW = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 10: "tenths"}


def CNT(d, k, ideas=None):
    """support: count k d-ths across whole bars."""
    w, r = divmod(k, d)
    bars = w + (1 if r else 0)
    tail = f"{w} wholes and {r} {_PW[d]}" if r else f"{w} whole{'s' if w != 1 else ''}"
    return SP([f"Take {k} {_PW[d]} pieces.", f"Fill whole strips: {d} pieces make 1 whole.", f"Count: {tail}."],
              [f"Draw {bars} bars, each cut into {d} parts.", f"Shade {k} parts: fill each bar before the next.", f"Count all the shaded parts: {k} over {d}."],
              f"“There are {d} {_PW[d]} in 1 whole. Count every part across the wholes.”",
              ideas or f"Count on in {d}s: one {d} for each whole.", [FB(d, k, bars)])


_SUP = {
    "prereq": [
        SP(["Fold a paper strip into 3 equal parts.", "Count the parts: 3."], ["Draw a bar in 3 parts.", "Number them 1, 2, 3."], "“3 thirds make 1 whole.”", "Touch each part as you count.", [FB(3, 3, 1)]),
        SP(["Put 4 quarter pieces on a whole strip.", "The strip is full: 1 whole."], ["Draw a bar in 4 parts.", "Shade all 4."], "“All the parts of a whole make 1 whole.”", "Try 3 thirds and 5 fifths too.", [FB(4, 4, 1)]),
        SP(["Put quarter pieces on a strip one at a time.", "Say each one: 1 quarter, 2 quarters, 3 quarters, 4 quarters."], ["Draw a line 0 to 1 in quarters.", "Write each fraction under its mark."],
           "“The denominator stays 4. Only the numerator counts on.”", "Clap on each quarter as you count.", [{"k": "numberline", "from": 0, "to": 1, "den": 4}]),
    ],
    "ido": [CNT(4, 12),
            SP(["Make 3 whole strips of thirds, 3 of fifths, 3 of tenths.", "Count the parts in each row: 9, 15, 30.", "Every row is 3 wholes."], ["Draw 3 rows of 3 bars.", "Cut each row into a different number of parts."],
               "“The same 3 wholes, cut into different parts. The denominator is the parts in 1 whole.”", "Lay 3 whole strips next to each row.", [FB(3, 9, 3), FB(5, 15, 3), FB(10, 30, 3)]),
            SP(["Walk a floor line 0 to 2 in quarters.", "Count 5 quarter steps.", "You passed 1 whole: 1 and 1 quarter."], ["Draw 2 lines lined up: wholes on top, quarters below.", "Mark 5 quarters on the bottom.", "Look up: 1 and 1 quarter."],
               "“A point has 2 names: 5 quarters and 1 and 1 quarter.”", "Count the jumps aloud from 0.", [{"k": "numberline", "from": 0, "to": 2, "den": 4, "marks": ["5/4"]}])],
    "wedo": [CNT(3, 12),
             SP(["Count the shaded halves in the first picture: 5.", "Count the shaded quarters in the second: 9."], ["Number the shaded parts.", "Write the number of shaded parts over the parts in 1 bar."],
                "“The denominator is the parts in ONE bar. The numerator counts every shaded part.”", "Do the halves first, then the quarters.", [FB(2, 5, 3), FB(4, 9, 3)]),
             SP(["Fill 1 strip with 6 sixths: 1 whole.", "Add 1 more sixth on a new strip.", "That is 7 sixths: 1 and 1 sixth, not 2."], ["Draw a line 0 to 2 in sixths.", "Mark 6 sixths and 7 sixths.", "Mark 12 sixths: that is 2."],
                "“1 more part is not 1 more whole.”", "Ask: how many sixths make 2 wholes?", [FB(6, 7, 2), {"k": "numberline", "from": 0, "to": 2, "den": 6, "marks": ["7/6", 2]}]),
             SP(["Make each fraction with pieces.", "Does it fill 1 whole strip or more? Then it is improper."], ["For each card, compare the top and bottom numbers.", "Top same or bigger: tick it."],
                "“Same as or greater than: 5 fifths counts too.”", "Sort the cards into 2 piles: less than 1 whole, 1 whole or more.", [FB(4, 7, 2), FB(5, 5, 1)])],
    "youdo": [CNT(4, 8, "Do 4 quarters first: 1 whole."),
              SP(["Take 12 counters.", "Make groups of 2, then 4, then 6.", "Count the groups: 6, 3, 2 wholes."], ["Draw 12 dots.", "Ring groups of the denominator.", "Count the rings."],
                 "“The denominator is the parts in 1 whole. Count groups of that size.”", "Start with 12 halves: count in 2s.", [FB(2, 12, 6), FB(4, 12, 3), FB(6, 12, 2)]),
              SP(["Count the shaded thirds: 8.", "Count the shaded fifths: 12."], ["Number the shaded parts.", "Write the count over the parts in 1 bar."], "“The denominator is the parts in ONE bar.”", "Do the thirds first.", [FB(3, 8, 3), FB(5, 12, 3)]),
              SP(["Take 5 third pieces: fill 1 strip with 3, put 2 on the next.", "Take 8 fifth pieces: fill 1 strip with 5, put 3 on the next."], ["Shade 1 whole bar first.", "Shade the rest on the next bar."],
                 "“5 thirds is more than 1 whole: fill one bar, then 2 more.”", "Count as you shade: 1, 2, 3 ...", [FB(3, 5, 2), FB(5, 8, 2)]),
              SP(["Walk a floor line 0 to 3 in thirds.", "Say each step: 1 third, 2 thirds, 3 thirds ...", "Write the missing ones."], ["Draw the line.", "Write every third under its mark."],
                 "“After 3 thirds we keep counting: 4 thirds, 5 thirds.”", "Chorus the count.", [{"k": "numberline", "from": 0, "to": 3, "den": 3}]),
              SP(["Take 15 counters. Make groups of 3: 5. Groups of 5: 3.", "Take 20 counters. Make groups of 10: 2."], ["Draw the dots.", "Ring groups of the denominator.", "Count the rings."],
                 "“Count groups the size of the denominator.”", "Count in 3s, 5s, 10s on fingers.", [FB(3, 15, 5), FB(5, 15, 3), FB(10, 20, 2)]),
              SP(["Take 11 third pieces.", "Fill strips: 3 full strips and 2 pieces left.", "11 thirds is 3 and 2 thirds."], ["Draw 4 bars in thirds.", "Shade 11 parts: fill each bar first."],
                 "“One picture, 2 names: 11 thirds and 3 and 2 thirds.”", "Count the parts, then count the full bars.", [FB(3, 11, 4)]),
              SP(["Make 1 whole with sixths: 6 pieces.", "Make 3 wholes: 18 pieces.", "Keep the cards with 7 to 17 sixths."], ["Draw a line 0 to 4 in sixths.", "Mark 6 sixths and 18 sixths.", "Mark each card. Circle the ones between."],
                 "“1 is 6 sixths and 3 is 18 sixths.”", "Write 1 and 3 as sixths first.", [{"k": "numberline", "from": 0, "to": 4, "den": 6, "marks": [1, 3, "13/6", "17/6"]}])],
    "exit": [CNT(4, 12, "Exit ticket: support only after the student tries alone."),
             SP(["Make each fraction with pieces.", "Does it fill 1 whole strip or more?"], ["Compare the top and bottom numbers on each card."],
                "“Same as or greater than: improper.”", "Exit ticket: support only after the student tries alone.", [FB(5, 5, 1), FB(4, 7, 2)])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p.get("guide", "") + _gd(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd(intro="In this box we add 57 + 26.", steps=["Add the tens: 50 + 20 = 70.", "Add the ones: 7 + 6 = 13.", "70 + 13 = 83."],
        point="13 ones is 1 ten and 3 ones, so 83.", ell="Frame: “57 + 26 = ___.”", tier2="Give base 10 blocks.",
        watch="Writing 713. Response: “13 ones is 1 ten and 3 ones.”", tools=[{"k": "column", "op": "+", "a": 57, "b": 26}],
        support=SP(["Build 57 and 26 with rods and cubes.", "Put the cubes together: 13. Exchange 10 for a rod.", "Count: 8 tens, 3 ones."], ["Draw a number line.", "Jump 20 from 57 to 77.", "Jump 6 to 83."],
                   "“10 ones make 1 ten.”", "Make 57 + 3 = 60 first, then add 23.", [{"k": "numberline", "from": 50, "to": 90, "step": 10, "open": True, "jumps": [[57, 77, "+20"], [77, 83, "+6"]]}])),
    _gd(intro="In this box we change QR 1 into dirhams.", steps=["QR 1 is 100 dirhams.", "Write 100."],
        point="100 dirhams make QR 1.", ell="Frame: “QR 1 = ___ dirhams.”", tier2="Give a play QR 1 note and dirham coins.",
        watch="Writing 10. Response: “How many 1 dh coins make QR 1? 100.”", tools=[{"k": "coins", "coins": [50, 50], "bills": [1], "grade": "Grade 3", "total": False}],
        support=SP(["Put a QR 1 note next to 2 coins of 50 dh.", "50 + 50 = 100 dh: the same as QR 1."], ["Draw the note and the 2 coins.", "Write = between them."],
                   "“QR 1 and 100 dirhams are the same money.”", "Swap 4 coins of 25 dh for the note too.", [{"k": "coins", "coins": [50, 50], "bills": [1], "grade": "Grade 3", "total": False}])),
    _gd(intro="In this box we compare 2 sixths and 5 sixths.", steps=["Both are sixths: same-size parts.", "5 parts is more than 2 parts.", "Circle 5 sixths."],
        point="Same denominator: the parts are the same size, so more parts is greater.", ell="Frame: “5 sixths is greater than 2 sixths.”", tier2="Give a sixths strip.",
        watch="Circling 2 sixths. Response: “Which has more shaded?”", tools=[{"k": "fractionbar", "den": 6, "shaded": 2}, {"k": "fractionbar", "den": 6, "shaded": 5}],
        support=SP(["Shade 2 and 5 parts on 2 sixths strips.", "Lay them side by side."], ["Draw 2 bars in 6 parts.", "Shade 2 and 5."], "“Same-size parts: count the parts.”", "Use 6 cubes: 2 red, then 5 red.", [{"k": "fractionbar", "den": 6, "shaded": 5}])),
    _gd(intro="In this box we write the multiplication for an array.", steps=["Count the rows: 3.", "Count in each row: 4.", "Write 3 × 4 = 12."],
        point="An array is equal rows: 3 rows of 4 is 3 × 4.", ell="Frame: “___ rows of ___ is 12.”", tier2="Give 12 counters to make the array.",
        watch="Writing 3 + 4 = 12. Response: “3 rows of 4 is 3 groups of 4: ×.”", tools=[{"k": "array", "rows": 3, "cols": 4}],
        support=SP(["Make 3 rows of 4 counters.", "Count the rows, then the counters in a row."], ["Draw the array.", "Ring each row."], "“Rows × in each row = total.”", "Turn the array: 4 rows of 3 is 12 too.", [{"k": "array", "rows": 3, "cols": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 57, "b": 26, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 57, "b": 26}, {"k": "numberline", "from": 50, "to": 90, "step": 10, "open": True, "jumps": [[57, 77, "+20"], [77, 83, "+6"]]}],
        [{"k": "coins", "coins": [50, 50], "bills": [1], "grade": "Grade 3", "total": False}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 200, "+50"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[2, "?"]], "answers": [200]}],
        [{"k": "fractionbar", "den": 6, "shaded": 2}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 5}}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "2/6", "show": "?"}]}],
        [{"k": "array", "rows": 3, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [3]}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 3, "shaded": 3, "bars": 1, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "den": 3}, {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}],
        [{"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "marks": [1]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": [0, "1/4", "1/2"], "marks": [{"at": "3/4", "show": "?"}, {"at": 1, "show": "?"}], "answers": ["3/4", "4/4"]}, {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 2}}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4}, {"k": "mixedfrac", "num": 12, "den": 4}],
        [{"k": "fractionbar", "den": 3, "shaded": 9, "bars": 3, "label": "9/3"}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "9/3", "show": "?"}]}, {"k": "mixedfrac", "num": 9, "den": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 5, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "marks": [{"at": "1 1/4", "show": "?"}], "answer": "1 1/4"}, {"k": "mixedfrac", "num": 5, "den": 4}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 3}, {"k": "mixedfrac", "num": 12, "den": 3}],
        [{"k": "fractionbar", "den": 2, "shaded": 5, "bars": 3, "label": "5/2"}, {"k": "numberline", "from": 0, "to": 3, "den": 2, "labels": "ends", "marks": [{"at": "5/2", "show": "?"}]}, {"k": "mixedfrac", "num": 5, "den": 2}],
        [{"k": "fractionbar", "den": 6, "shaded": 7, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 6}, {"k": "mixedfrac", "num": 7, "den": 6}],
        [{"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2, "label": "7/4"}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": [{"at": "7/4", "show": "?"}]}, {"k": "mixedfrac", "num": 7, "den": 4}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1, "label": "4/4"}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4", "show": "?"}]}, {"k": "mixedfrac", "num": 8, "den": 4}],
        [{"k": "fractionbar", "den": 2, "shaded": 12, "bars": 6, "label": "12/2"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": "ends", "marks": [{"at": "12/2", "show": "?"}]}, {"k": "mixedfrac", "num": 12, "den": 2}],
        [{"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3, "label": "8/3"}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "8/3", "show": "?"}]}, {"k": "mixedfrac", "num": 8, "den": 3}],
        [{"k": "fractionbar", "den": 3, "shaded": "?", "bars": 2, "answer": 5, "label": "5/3"}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends"}, {"k": "mixedfrac", "num": 5, "den": 3}],
        [{"k": "fractionbar", "den": 3, "shaded": 9, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3}, {"k": "mixedfrac", "num": 9, "den": 3}],
        [{"k": "fractionbar", "den": 3, "shaded": 15, "bars": 5, "label": "15/3"}, {"k": "numberline", "from": 0, "to": 5, "den": 3, "labels": "ends", "marks": [{"at": "15/3", "show": "?"}]}, {"k": "mixedfrac", "num": 15, "den": 3}],
        [{"k": "fractionbar", "den": 3, "shaded": 11, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 3}, {"k": "mixedfrac", "num": 11, "den": 3}],
        [{"k": "numberline", "from": 0, "to": 4, "den": 6, "marks": [1, 3]}, {"k": "compare", "a": 1, "b": 3, "towers": True}, {"k": "fractionbar", "den": 6, "shaded": 18, "bars": 3}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4}, {"k": "mixedfrac", "num": 12, "den": 4}],
        [{"k": "fractionbar", "den": 5, "shaded": 5, "bars": 1, "label": "5/5"}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "5/5", "show": "?"}]}, {"k": "mixedfrac", "num": 7, "den": 4}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "base10", "a": 57, "b": 26, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 90, "step": 10, "open": True, "jumps": [[57, 77, "+20"], [77, 83, "+6"]]}),
        ({"k": "coins", "coins": [50, 50], "bills": [1], "grade": "Grade 3", "total": False}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 200, "+50"]], "label": "dh"}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 2}, {"k": "fractionbar", "den": 6, "shaded": 2}),
        ({"k": "array", "rows": 3, "cols": 4}, {"k": "array", "rows": 3, "cols": 4}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3}, {"k": "fractionbar", "den": 3, "shaded": 3, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": [0, "1/4", "1/2"], "marks": [{"at": "3/4", "show": "?"}, {"at": 1, "show": "?"}], "answers": ["3/4", "4/4"]}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": 9, "bars": 3, "label": "9/3"}),
        ({"k": "numberline", "from": 0, "to": 2, "den": 4, "marks": [{"at": "1 1/4", "show": "?"}], "answer": "1 1/4"}, {"k": "fractionbar", "den": 4, "shaded": 5, "bars": 2}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}),
        ({"k": "fractionbar", "den": 2, "shaded": 5, "bars": 3}, {"k": "fractionbar", "den": 2, "shaded": 5, "bars": 3, "label": "5/2"}),
        ({"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "numberline", "from": 0, "to": 2, "den": 6}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2, "label": "7/4"}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1, "label": "4/4"}),
        ({"k": "fractionbar", "den": 2, "shaded": 12, "bars": 6}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": "ends", "marks": [{"at": "12/2", "show": "?"}]}),
        ({"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}, {"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3, "label": "8/3"}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": "?", "bars": 2, "answer": 5, "label": "5/3"}),
        ({"k": "numberline", "from": 0, "to": 3, "den": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3}),
        ({"k": "fractionbar", "den": 3, "shaded": 15, "bars": 5}, {"k": "numberline", "from": 0, "to": 5, "den": 3, "labels": "ends", "marks": [{"at": "15/3", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": 11, "bars": 4}),
        ({"k": "numberline", "from": 0, "to": 4, "den": 6, "marks": [1, 3, "13/6", "17/6"]}, {"k": "numberline", "from": 0, "to": 4, "den": 6, "marks": [1, 3]}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 5}, {"k": "fractionbar", "den": 5, "shaded": 5, "bars": 1, "label": "5/5"}),
    ],
})
