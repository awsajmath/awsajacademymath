"""G3 · Partition a mixed number.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 3 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: mixed numbers as whole bars plus a part-shaded bar, part-whole models with
mixed numbers, and missing-number sentences. Mixed numbers are split into a whole number and a fraction, and in other
ways (3 2/5 = 1 + 2 2/5). No improper fractions, no comparing (W09)."""
from lessons import SBOX, BOX, choices, lines
from defs._yb24 import gd as _gd, upgrade, calc as wcalc, Wm, wq, finish
from lessons import coins_svg
from defs._w07_g3 import track, xeq, row, col, lab, M
from defs._g3_fractions import pwf, mixbar
from defs._g4_fractions import barsm

MX = lambda fs=30: xeq([("m", None, None, None)], fs=fs, write=True)
PW = lambda whole, parts, r=48: pwf(whole, parts, r=r, fs=24, gap=30)
Q = lambda *items: xeq(list(items), fs=30)
PWB = lambda whole, parts, r=66: pwf(whole, parts, r=r, fs=32, gap=34)     # bigger, for 2 or 3 models in one cell

L = dict(
    id="G3_Partition_a_mixed_number", warm_h=30, check_h=48,
    tools=["rod", "counters", "numberline", "grid"],
    grade="Grade 3",
    title="Partition a mixed number",
    ican="I can split a mixed number into a whole number and a fraction, and in other ways.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 3",
    warm_domains=["Place value", "Add and subtract", "Time", "Money"],
    warm=[
        dict(low=dict(q=f'What is the value of the 9 in 194?<p class="big">{SBOX}</p>', a="90", slide="What is the value of the 9 in 194?"),
             high=dict(q=f'What is 10 more than 795?<p class="big">{SBOX}</p>', a="805", slide="What is 10 more than 795?")),
        dict(low=dict(q=f'<p class="big">56 + 35 = {SBOX}</p>', a="91", slide="56 + 35 = ___"),
             high=dict(q=f'<p class="big">800 − 347 = {SBOX}</p>', a="453", slide="800 − 347 = ___")),
        dict(low=dict(q=f'The hour hand is between 1 and 2. The minute hand points to 6. It is<p class="big">1:{SBOX}</p>', a="30",
                      slide="The hour hand is between 1 and 2. The minute hand points to 6. It is 1:___"),
             high=dict(q=f'The hour hand is just before 12. The minute hand points to 10. It is<p class="big">11:{SBOX}</p>', a="50",
                       slide="The hour hand is just before 12. The minute hand points to 10. It is 11:___")),
        dict(low=dict(q=f'4 dimes and 3 pennies.<p class="big">{SBOX} ¢</p>', a="43¢", slide="4 dimes and 3 pennies = ___ cents"),
             high=dict(q=f'1 quarter, 4 dimes and 2 nickels.<p class="big">{SBOX} ¢</p>', a="75¢", slide="1 quarter, 4 dimes and 2 nickels = ___ cents")),
    ],
    prereq=[
        dict(q=f'Complete the part-whole model. {PW("52", ["50", None], r=40)}', a="2", slide="52 = 50 + ___"),
        dict(q=f'Count on in thirds. {track([(2, 3), "1", None], fs=24, ch=76, minw=84)}', a="1 1/3", slide="Count on in thirds: 2/3, 1, ___"),
        dict(q=f'What fraction is shaded? {barsm(5, 3, n=1, w=260, h=44)}{xeq([(None, None)], fs=26, write=True)}', a="3/5", slide="What fraction is shaded?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("whole number part", "the 2 in 2 3/4"), ("fraction part", "the 3/4 in 2 3/4")],
        svg=row(mixbar(4, 2, 3, w=220, h=36), PW(M(2, 3, 4), ["2", (3, 4)]), gap=40),
        rule="A mixed number is a whole number and a fraction: 2 3/4 = 2 + 3/4. We can also split the wholes in other ways: 2 3/4 = 1 + 1 3/4.",
        stem="___ is made of ___ wholes and ___.",
    ),
    ido=[
        dict(prompt="What mixed number is shown?", svg=mixbar(5, 2, 3, w=300, h=40), work=MX(), a="2 3/5",
             notes="SAY: 'Each bar is 1 whole.' Count the full bars: 1, 2. 'The last bar is split into 5 equal parts. 3 are shaded: 3/5.' 'So 2 wholes and 3/5: 2 3/5.' Write it."),
        dict(prompt="Partition the mixed number into a whole number and a fraction.", svg=PW(M(3, 1, 4), [None, None]), a="3 and 1/4: 3 1/4 = 3 + 1/4",
             notes="THINK ALOUD: 'The big number is the whole number part: 3. The fraction is 1/4.' Write 3 and 1/4 in the parts. SAY: '3 1/4 is 3 wholes and 1/4.' Write 3 1/4 = 3 + 1/4."),
        dict(prompt="Partition 4 2/5 in two ways.", svg=row(PWB(M(4, 2, 5), ["4", None]), PWB(M(4, 2, 5), ["3", None]), gap=60),
             a="4 + 2/5 and 3 + 1 2/5",
             notes="First way: 4 and 2/5. SAY: 'Now I take only 3 of the wholes. 1 whole is left with the 2/5: 1 2/5.' Show it on bars: cover 3 bars. '4 2/5 = 3 + 1 2/5.'"),
    ],
    wedo=[
        dict(prompt="What mixed number is shown?", svg=mixbar(6, 1, 5, w=300, h=40), work=MX(), a="1 5/6",
             notes="Partner A counts the full bars (1). Partner B names the fraction (5/6). Both say: '1 whole and 5/6: 1 5/6.'"),
        dict(prompt="Partition the mixed number into a whole number and a fraction.", svg=PW(M(5, 6, 7), [None, None]), a="5 and 6/7",
             notes="ASK: 'What is the whole number part?' (5.) 'The fraction part?' (6/7.) Chorus: '5 6/7 = 5 + 6/7.'"),
        dict(prompt="Complete.", svg=col(Q(M(6, 5, 8), "=", "6", "+", (None, None)), Q("4", "+", (None, None), "=", M(4, 1, 3)), gap=12),
             a="5/8 and 1/3",
             notes="ASK: 'What is missing: the whole or the fraction?' Partners say the missing part, then write it. SAY: 'The = sign means both sides are the same amount.'"),
        dict(prompt="Complete the part-whole model.", svg=PW(M(3, 2, 5), ["1", None]), a="2 2/5",
             notes="ASK: 'We took 1 whole. How many wholes are left?' (2.) 'Where is the 2/5?' (Still there.) SAY: '3 2/5 = 1 + 2 2/5.' Check with 3 bars and 2/5."),
    ],
    youdo=[
        dict(stars=1, prompt="What mixed number is shown?", svg=mixbar(6, 3, 1, w=300, h=36), work=MX(), a="3 1/6"),
        dict(stars=1, prompt="Complete the part-whole models.", svg=row(PWB(M(3, 1, 2), ["3", None]), PWB(M(1, 7, 9), [None, (7, 9)]), gap=60),
             a="1/2 and 1"),
        dict(stars=1, prompt="Complete.", svg=col(Q(M(7, 1, 5), "=", "box", "+", (1, 5)), Q("8", "+", (None, None), "=", M(8, 2, 9)), gap=12),
             a="7 and 2/9"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=PW(M(5, 7, 9), ["3", None]), a="2 7/9"),
        dict(stars=2, prompt="Complete.", svg=col(Q(M(4, 3, 4), "=", "3", "+", ("m", None, None, None)), Q("2", "+", ("m", None, None, None), "=", M(5, 1, 3)), gap=12),
             a="1 3/4 and 3 1/3"),
        dict(stars=2, prompt="Circle all the ways to make 3 5/8.", work=choices(["3 + 5/8", "2 + 1 5/8", "1 + 3 5/8", "3 1/8 + 4/8"]),
             a="3 + 5/8, 2 + 1 5/8 and 3 1/8 + 4/8 (1 + 3 5/8 is 4 5/8)"),
        dict(stars=3, prompt="Jack and Sam partition 6 4/7. Who is right?",
             svg=row(lab(PWB(M(6, 4, 7), ["6", (4, 7)]), "Jack"), lab(PWB(M(6, 4, 7), ["2", M(4, 4, 7)]), "Sam"), gap=60),
             work=choices(["Jack", "Sam", "Both"]), a="Both. 6 + 4/7 = 6 4/7 and 2 + 4 4/7 = 6 4/7."),
        dict(stars=3, prompt="Partition 2 5/8 in three different ways.", svg=row(PWB(M(2, 5, 8), [None, None], r=60), PWB(M(2, 5, 8), [None, None], r=60), PWB(M(2, 5, 8), [None, None], r=60), gap=40),
             a="For example: 2 + 5/8, 1 + 1 5/8, 2 1/8 + 4/8 (or 1 2/8 + 1 3/8)."),
    ],
    exit=[
        dict(wide=True, prompt="Partition 4 2/3 into a whole number and a fraction.", svg=PW(M(4, 2, 3), [None, None]), work="", a="4 and 2/3"),
        dict(wide=True, prompt="Complete.", svg=Q(M(2, 4, 5), "=", "1", "+", ("m", None, None, None)), work="", a="1 4/5"),
    ],
)

# ---------- Guide D (WRM Y4 Spring Block 3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 3 · Partition a mixed number"
L["guide_url"] = "https://drive.google.com/file/d/18ZFs5OR7dhrPXAUuvtxbyhU0sXF3P2Bw/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A mixed number is a whole number and a fraction, and we can split it in more than one way: “3 2/5 = 3 + 2/5 = 1 + 2 2/5.”</p>
<div class="dnm"><b>Do not miss:</b> the fraction part keeps its denominator. When we split off some wholes, the rest of the wholes stay with the fraction.</div>
<h4>Key model</h4><p>Whole bars plus a part-shaded bar, and a part-whole model with mixed numbers.</p>
<h4>Avoid</h4><p>Improper fractions (W09). Do not write 3 2/5 = 3 + 2: the fraction is 2/5, not 2.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Part-whole with whole numbers: 52 = 50 + 2.</li><li>Count on past 1: 1 1/3.</li><li>Name 3/5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot fill a part-whole model with whole numbers, model 52 = 50 + 2 with base 10 blocks first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>partition</b> = split a number into parts</li><li><b>whole number part</b> = the 2 in 2 3/4</li><li><b>fraction part</b> = the 3/4 in 2 3/4</li></ul>
<h4>Teacher words</h4><ul><li>“How many wholes? What fraction?”</li><li>“Take some wholes. What is left?”</li><li>“The fraction stays the same.”</li></ul>
<h4>Routine</h4><p>Count the whole bars, name the fraction, write the mixed number, then partition it: whole + fraction, or some wholes + the rest.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read 2 3/5 from bars.</li><li>Split 3 1/4 into 3 and 1/4.</li><li>Split 4 2/5 two ways: 4 + 2/5 and 3 + 1 2/5.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 3 + 1 for 3 1/4:</b> “The fraction is 1/4.”</li><li><b>Writing 3 + 2/5 for 4 2/5:</b> “4 wholes. You took 3. How many wholes are left?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the whole number part, partner B says the fraction part; both say the full sentence.</p>
<h4>Watch for</h4><ul><li><b>Losing the fraction (3 2/5 = 1 + 2):</b> “Where did the 2/5 go?”</li><li><b>Mixing up which part is missing:</b> “Cover the part you know.”</li></ul>
<h4>If stuck</h4><p>Build the mixed number with fraction strips and physically move wholes into a second group.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: whole + fraction. Leave the other partitions (★★★) until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 2/3 = 4 + 2/3. Shows: whole and fraction parts.</li><li>2 4/5 = 1 + 1 4/5. Shows: partitions the wholes.</li></ul>
<h4>Show call</h4><p>Lina writes 3 4/6 = 3 + 4. “Is Lina right?” (No. 3 4/6 = 3 + 4/6: the fraction part keeps its denominator.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is made of ___ wholes and ___.” “___ = ___ + ___.”</p><h4>Support</h4><p>Fraction strips, part-whole mats.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock face with hands and real coins.")
L["learn_guide"] = _gd(point="A mixed number = a whole number + a fraction. The wholes can be split in other ways too.",
                       ell="Pre-teach 3 words: partition (break apart with hands), whole number part, fraction part (point to each part of 2 3/4).",
                       student="“___ is made of ___ wholes and ___.” Rehearse: choral, partner, alone.",
                       tier2="Build 2 3/4 with fraction strips; slide the wholes and the fraction apart.")
for p, g in zip(L["prereq"], [
    _gd(point="Part-whole with whole numbers.", say="“52 is 50 and ___.”", ell="Frame: “52 = 50 + ___.”",
        tier2="Use base 10 blocks.", watch="Writing 102 (adds). Response: “The parts make the whole.”"),
    _gd(point="Count on past 1.", say="“After 1 comes 1 and ___.”", ell="Chorus the count.",
        tier2="Point along a 0 to 2 line in thirds.", watch="Writing 1/3. Response: “Keep the 1.”"),
    _gd(point="Read a fraction.", say="“All the parts on the bottom.”", ell="Frame: “___/___ is shaded.”",
        tier2="Touch and count.", watch="Writing 3/2. Response: “Count ALL the parts.”",
        stuck="Gate: if part-whole is not secure, model it with blocks first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Read a mixed number from bars.", say="“2 wholes and 3/5.”", student="“2 3/5.”",
        ell="Point to the wholes, then the fraction.", tier2="Build it with fraction strips.",
        watch="Writing 13/5 or 3/5. Response: “How many FULL bars?”"),
    _gd(point="Whole number part + fraction part.", say="“3 wholes and 1/4.”", student="“3 1/4 = 3 + 1/4.”",
        ell="Frame: “___ is made of ___ wholes and ___.”", tier2="Separate strips into wholes and the fraction.",
        watch="Writing 3 and 1. Response: “The fraction is 1/4.”"),
    _gd(point="Split the wholes another way.", say="“Take 3 wholes. 1 whole and 2/5 are left.”", student="“4 2/5 = 3 + 1 2/5.”",
        ell="Frame: “___ = ___ + ___.”", tier2="Cover 3 bars with a sheet of paper.",
        watch="Writing 2/5 in the second part. Response: “4 wholes, you took 3. Is 1 whole left?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read 1 5/6 from bars.", say="“Full bars first.”", student="“1 5/6.”",
        ell="Partners say: “1 whole and 5/6.”", tier2="Count the shaded sixths.", watch="Writing 5/6. Response: “Is there a full bar?”"),
    _gd(point="Whole + fraction.", say="“5 and 6/7.”", student="“5 6/7 = 5 + 6/7.”",
        ell="Chorus the sentence.", tier2="Cover the fraction, read the whole; cover the whole, read the fraction.",
        watch="Writing 56 and 7. Response: “The whole is 5. The fraction is 6/7.”"),
    _gd(point="Missing whole or fraction part.", say="“What is missing?”", student="“6 5/8 = 6 + 5/8.”",
        ell="Frame: “The missing part is ___.”", tier2="Cover the part you know with a finger.",
        watch="Writing 6 5/8 in the box. Response: “6 is already there.”"),
    _gd(point="Take 1 whole: the rest stays with the fraction.", say="“3 wholes, take 1.”", student="“3 2/5 = 1 + 2 2/5.”",
        ell="Frame: “___ = 1 + ___.”", tier2="Move 1 strip away.",
        watch="Writing 2/5 or 2. Response: “How many wholes are left? Is the 2/5 still there?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read a mixed number from bars.",
        steps="1. Count the full bars: 3. 2. Name the fraction: 1/6. 3. Write 3 1/6.",
        tell="“Full bars are the whole number.”", ell="Frame: “___ wholes and ___.”",
        tier2="Point to each full bar.", watch="Writing 19/6 or 1/6. Response: “How many full bars?”"),
    _gd(point="Find the missing part.",
        steps="1. Whole number part or fraction part? 2. Write the missing one.",
        tell="“Cover the part you know.”", ell="Frame: “The missing part is ___.”",
        tier2="Point to the whole number and the fraction in the mixed number.", watch="Writing 3 1/2 again. Response: “3 is there. What else?”"),
    _gd(point="Missing whole or fraction in a sentence.",
        steps="1. Read the mixed number. 2. Is the whole or the fraction missing? 3. Write it.",
        tell="“7 1/5 is 7 and 1/5.”", ell="Frame: “___ = ___ + ___.”",
        tier2="Underline the whole number part in one color.", watch="Writing 2 for the second. Response: “The fraction is 2/9.”"),
    _gd(point="★★ Take some wholes.",
        steps="1. 5 wholes. 2. Take 3: 2 wholes left. 3. Keep the 7/9: 2 7/9.",
        tell="“The fraction goes with the wholes that are left.”", ell="Frame: “5 7/9 = 3 + ___.”",
        tier2="Draw 5 bars; cross out 3.", watch="Writing 7/9 or 2. Response: “Wholes left AND the fraction.”"),
    _gd(point="★★ Missing mixed-number part.",
        steps="1. Compare the whole numbers: 4 − 3 = 1. 2. Keep the fraction: 1 3/4.",
        tell="“How many wholes are left?”", ell="Frame: “The missing part is ___.”",
        tier2="Use fraction strips.", watch="Writing 1 for the first. Response: “Where is the 3/4?”"),
    _gd(point="★★ Missing fraction or mixed number.",
        steps="1. 3 1/8 to 3 5/8: the whole stays. 2. 1/8 to 5/8 is 4/8. 3. Second: 3 5/8 is 3 3/8 and 2/8.",
        tell="“What changes: the whole or the fraction?”", ell="Frame: “___ + ___ = ___.”",
        tier2="Count on in eighths on a line from 3 to 4.", watch="Writing 4 or 3 3. Response: “Write the fraction with its denominator.”"),
    _gd(point="★★★ Different partitions, same amount.", student="“Both. 6 + 4/7 and 2 + 4 4/7 both make 6 4/7.”",
        steps="1. Add Jack's parts: 6 4/7. 2. Add Sam's parts: 2 + 4 = 6 wholes and 4/7. 3. Both match.",
        tell="“Add the parts back together.”", ell="Frame: “___ is right because ___.”",
        tier2="Build 6 4/7 with strips and split it both ways.", watch="Choosing Jack only. Response: “Add Sam's parts.”",
        reveals="Sees that a mixed number can be split in many ways. Skip if overloaded."),
    _gd(point="★★★ Make three partitions.",
        steps="1. Whole + fraction: 2 + 5/8. 2. Split the wholes: 1 + 1 5/8. 3. Split the fraction: 2 1/8 + 4/8.",
        tell="“Split the wholes, or split the fraction.”", ell="Frame: “2 5/8 = ___ + ___.”",
        tier2="Give 2 whole strips and 5 eighths to move around.", watch="Parts that do not add to 2 5/8. Response: “Put the parts back together.”",
        reveals="Flexible partitioning, including splitting the fraction part."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Whole + fraction.", ell="Read the task aloud once.", tier2="Model on the sheet; no prompting.",
        watch="Writing 4 and 2. Note it for tomorrow.", reveals="Keeps the fraction part whole."),
    _gd(point="Split the wholes.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 4/5 or 1. Note it for tomorrow.", reveals="Knows the rest of the wholes stay with the fraction."),
]): p["guide"] = g


# ---------- Year build yb24 (24 Nov): spaced 4-box warm-up (Qatari money), student line, intro / steps / tools,
# the test's "circle all" format, teacher wording with fractions in words ----------
MF = lambda w, n, d: {"k": "mixedfrac", "whole": w, "num": n, "den": d}
FB = lambda w, n, d: {"k": "fractionbar", "den": d, "shaded": w * d + n, "bars": w + (1 if n else 0)}
PWT = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}
WARM4 = [
    wcalc("6 × 8 =", "48", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([100, 50, 25, 10], grade="Grade 3"), "QR {B}"), "QR 1.85",
       "Count the money: QR 1, 0.50, 0.25, 0.10. QR ___", "Money", "last term"),
    Wm(wq("Count on in fifths.", track([(1, 5), (2, 5), None, (4, 5)], fs=24, ch=76, minw=84), None), "3/5",
       "Count on in fifths: 1/5, 2/5, ___, 4/5", "Fractions", "last week"),
    wcalc("36 ÷ 4 =", "9", "Division facts", "last month"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we split 52 into tens and ones.", steps=["52 is 50 and 2.", "50 is one part.", "Write 2 in the empty part."], tools=[PWT(52, [50, "?"])]),
        dict(intro="In this problem we count on in thirds past 1.", steps=["Say 2 thirds, 1.", "Count 1 more third.", "Write 1 and 1 third."], tools=[{"k": "numberline", "from": 0, "to": 2, "den": 3}]),
        dict(intro="In this problem we name the shaded fraction.", steps=["Count all the equal parts: 5.", "Count the shaded parts: 3.", "Write 3 over 5."], tools=[{"k": "fractionbar", "den": 5, "shaded": 3}]),
    ],
    "ido": [
        dict(intro="In this problem we read a mixed number from bars.", steps=["Count the full bars: 2 wholes.", "The last bar: 3 of 5 parts.", "Write 2 and 3 fifths."], tools=[FB(2, 3, 5), MF(2, 3, 5)],
             point="Each full bar is 1 whole, so we count wholes first; the part-shaded bar is the fraction part. 2 and 3 fifths means 2 + 3 fifths."),
        dict(intro="In this problem we split 3 and 1 quarter.", steps=["The whole number part is 3.", "The fraction part is 1 quarter.", "Write 3 and 1 quarter in the parts."], tools=[PWT("3 1/4", [3, "1/4"]), FB(3, 1, 4)]),
        dict(intro="In this problem we split 4 and 2 fifths in two ways.", steps=["First way: 4 and 2 fifths.", "Second way: take only 3 wholes.", "1 whole and 2 fifths are left: 1 and 2 fifths."], tools=[FB(4, 2, 5)],
             point="The amount does not change: we only move where the wholes go. 3 + 1 and 2 fifths is still 4 and 2 fifths."),
    ],
    "wedo": [
        dict(intro="In this problem we read 1 mixed number from bars.", steps=["Count the full bars: 1.", "The last bar: 5 of 6 parts.", "Write 1 and 5 sixths."], tools=[FB(1, 5, 6), MF(1, 5, 6)]),
        dict(intro="In this problem we split 5 and 6 sevenths.", steps=["Whole number part: 5.", "Fraction part: 6 sevenths.", "Write them in the parts."], tools=[PWT("5 6/7", [5, "6/7"])]),
        dict(intro="In this problem we find the missing part.", steps=["6 and 5 eighths = 6 + ?: the fraction is missing.", "4 + ? = 4 and 1 third: the fraction is missing.", "Write 5 eighths and 1 third."], tools=[MF(6, 5, 8), MF(4, 1, 3)]),
        dict(intro="In this problem we take 1 whole from 3 and 2 fifths.", steps=["The whole is 3 and 2 fifths.", "One part is 1.", "2 wholes and 2 fifths are left."], tools=[PWT("3 2/5", [1, "?"]), FB(3, 2, 5)]),
    ],
    "youdo": [
        dict(intro="In this problem we read a mixed number from bars.", tools=[FB(3, 1, 6), MF(3, 1, 6)]),
        dict(intro="In this problem we complete two part-whole models.", tools=[PWT("3 1/2", [3, "?"]), PWT("1 7/9", ["?", "7/9"])]),
        dict(intro="In this problem we find the missing whole or fraction.", tools=[MF(7, 1, 5), MF(8, 2, 9)]),
        dict(intro="In this problem we take 3 wholes from 5 and 7 ninths.", tools=[PWT("5 7/9", [3, "?"]), FB(5, 7, 9)]),
        dict(intro="In this problem the missing part is a mixed number.", tools=[FB(4, 3, 4), FB(5, 1, 3)]),
        dict(intro="In this problem we circle all the ways to make 3 and 5 eighths.", tools=[FB(3, 5, 8), MF(3, 5, 8)],
             point="Add the wholes, then add the eighths. A way is right when it makes 3 wholes and 5 eighths.",
             steps="1. Look at one choice. 2. Add the whole numbers. 3. Add the eighths. 4. Is it 3 and 5 eighths? Circle it. 5. Check every choice.",
             tell="“Circle ALL the right ways. There is more than one.”",
             ell="Frame: “___ + ___ makes 3 and 5 eighths.”", tier2="Fraction bars: 3 whole bars and 5 eighths to move.",
             watch="Circling 1 + 3 and 5 eighths. Response: “1 + 3 wholes is 4 wholes. Is that 3?”"),
        dict(intro="In this problem we check Jack's and Sam's partitions.", tools=[FB(6, 4, 7)]),
        dict(intro="In this problem we partition 2 and 5 eighths in three ways.", tools=[FB(2, 5, 8)]),
    ],
    "exit": [
        dict(intro="In this problem we split 4 and 2 thirds.", steps=["Whole number part: 4.", "Fraction part: 2 thirds.", "Write them in the parts."]),
        dict(intro="In this problem 1 whole is one part.", steps=["2 and 4 fifths take 1 whole.", "1 whole and 4 fifths are left.", "Write 1 and 4 fifths."]),
    ],
}, WARM4, "In this lesson we will partition a mixed number. We split it into a whole number and a fraction, and in other ways.",
   "Multiplication chart for 6 × 8; play coins; a fraction strip in fifths; 36 counters in 4 groups.",
   learn=dict(intro="In this part we learn 3 words: partition, whole number part, fraction part.",
              point="A mixed number is wholes plus a fraction, so we can split it at the wholes in many ways and the amount stays the same."))
finish(L)
