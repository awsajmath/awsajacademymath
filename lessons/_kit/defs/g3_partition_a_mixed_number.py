"""G3 · Partition a mixed number.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 3 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: mixed numbers as whole bars plus a part-shaded bar, part-whole models with
mixed numbers, and missing-number sentences. Mixed numbers are split into a whole number and a fraction, and in other
ways (3 2/5 = 1 + 2 2/5). No improper fractions, no comparing (W09)."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._w07_g3 import track, xeq, row, col, lab, M
from defs._g3_fractions import pwf, mixbar
from defs._g4_fractions import barsm

MX = lambda fs=30: xeq([("m", None, None, None)], fs=fs, write=True)
PW = lambda whole, parts, r=48: pwf(whole, parts, r=r, fs=24, gap=30)
Q = lambda *items: xeq(list(items), fs=30)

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
        dict(prompt="Partition 4 2/5 in two ways.", svg=row(PW(M(4, 2, 5), ["4", None]), PW(M(4, 2, 5), ["3", None]), gap=50),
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
        dict(stars=1, prompt="Complete the part-whole models.", svg=row(PW(M(3, 1, 2), ["3", None]), PW(M(1, 7, 9), [None, (7, 9)]), gap=50),
             a="1/2 and 1"),
        dict(stars=1, prompt="Complete.", svg=col(Q(M(7, 1, 5), "=", "box", "+", (1, 5)), Q("8", "+", (None, None), "=", M(8, 2, 9)), gap=12),
             a="7 and 2/9"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=PW(M(5, 7, 9), ["3", None]), a="2 7/9"),
        dict(stars=2, prompt="Complete.", svg=col(Q(M(4, 3, 4), "=", "3", "+", ("m", None, None, None)), Q("2", "+", ("m", None, None, None), "=", M(5, 1, 3)), gap=12),
             a="1 3/4 and 3 1/3"),
        dict(stars=2, prompt="Complete.", svg=col(Q(M(3, 1, 8), "+", (None, None), "=", M(3, 5, 8)), Q(("m", None, None, None), "+", (2, 8), "=", M(3, 5, 8)), gap=12),
             a="4/8 and 3 3/8"),
        dict(stars=3, prompt="Jack and Sam partition 6 4/7. Who is right?",
             svg=row(lab(PW(M(6, 4, 7), ["6", (4, 7)]), "Jack"), lab(PW(M(6, 4, 7), ["2", M(4, 4, 7)]), "Sam"), gap=50),
             work=choices(["Jack", "Sam", "Both"]), a="Both. 6 + 4/7 = 6 4/7 and 2 + 4 4/7 = 6 4/7."),
        dict(stars=3, prompt="Partition 2 5/8 in three different ways.", svg=col(row(PW(M(2, 5, 8), [None, None], r=52), PW(M(2, 5, 8), [None, None], r=52), gap=50), PW(M(2, 5, 8), [None, None], r=52), gap=16),
             a="For example: 2 + 5/8, 1 + 1 5/8, 2 1/8 + 4/8 (or 1 2/8 + 1 3/8)."),
    ],
    exit=[
        dict(wide=True, prompt="Partition 4 2/3 into a whole number and a fraction.", svg=PW(M(4, 2, 3), [None, None]), work="", a="4 and 2/3"),
        dict(wide=True, prompt="2 4/5 = 1 + ___", svg=Q(M(2, 4, 5), "=", "1", "+", ("m", None, None, None)), work="", a="1 4/5"),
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
        tier2="Underline the whole number part in one colour.", watch="Writing 2 for the second. Response: “The fraction is 2/9.”"),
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
