"""G3 · Break apart a mixed number.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 3 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: mixed numbers as whole bars plus a part-shaded bar, part-whole models with
mixed numbers, and missing-number sentences. Mixed numbers are split into a whole number and a fraction, and in other
ways (3 2/5 = 1 + 2 2/5). No improper fractions, no comparing (W09)."""
import svg
from defs._yb46 import clock as _clock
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
    title="Break apart a mixed number",
    ican="I can split a mixed number into a whole number and a fraction, and in other ways.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 3",
    warm_domains=["Place value", "Add and subtract", "Time", "Money"],
    # warm-up: L["warm4"] at the end of the file (yb24 upgrade; the old US-coin warm rows are gone)
    prereq=[
        dict(q=f'Complete the part-whole model. {PW("52", ["50", None], r=40)}', a="2", slide="52 = 50 + ___"),
        dict(q=f'Count on in thirds. {track([(2, 3), "1", None], fs=24, ch=76, minw=84)}', a="1 1/3", slide="Count on in thirds: 2/3, 1, ___"),
        dict(q=f'What fraction is shaded? {barsm(5, 3, n=1, w=260, h=44)}{xeq([(None, None)], fs=26, write=True)}', a="3/5", slide="What fraction is shaded?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("whole number part", "how many wholes"), ("fraction part", "the part less than 1 whole")],
        svg=row(mixbar(4, 2, 3, w=220, h=36), PW(M(2, 3, 4), ["2", (3, 4)]), gap=40),
        rule="A mixed number is a whole number and a fraction: 2 3/4 = 2 + 3/4. We can also split the wholes in other ways: 2 3/4 = 1 + 1 3/4.",
        stem="___ is made of ___ wholes and ___.",
    ),
    ido=[
        dict(prompt="What mixed number is shown?", svg=mixbar(5, 2, 3, w=300, h=40), work=MX(), a="2 3/5",
             notes="SAY: 'Each bar is 1 whole.' Count the full bars: 1, 2. 'The last bar is split into 5 equal parts. 3 are shaded: 3/5.' 'So 2 wholes and 3/5: 2 3/5.' Write it."),
        dict(prompt="Break apart the mixed number into a whole number and a fraction.", svg=PW(M(3, 1, 4), [None, None]), a="3 and 1/4: 3 1/4 = 3 + 1/4",
             notes="THINK ALOUD: 'The big number is the whole number part: 3. The fraction is 1/4.' Write 3 and 1/4 in the parts. SAY: '3 1/4 is 3 wholes and 1/4.' Write 3 1/4 = 3 + 1/4."),
        dict(prompt="Break apart 4 2/5 in two ways.", svg=row(PWB(M(4, 2, 5), ["4", None]), PWB(M(4, 2, 5), ["3", None]), gap=60),
             a="4 + 2/5 and 3 + 1 2/5",
             notes="First way: 4 and 2/5. SAY: 'Now I take only 3 of the wholes. 1 whole is left with the 2/5: 1 2/5.' Show it on bars: cover 3 bars. '4 2/5 = 3 + 1 2/5.'"),
    ],
    wedo=[
        dict(prompt="What mixed number is shown?", svg=mixbar(6, 1, 5, w=300, h=40), work=MX(), a="1 5/6",
             notes="Partner A counts the full bars (1). Partner B names the fraction (5/6). Both say: '1 whole and 5/6: 1 5/6.'"),
        dict(prompt="Break apart the mixed number into a whole number and a fraction.", svg=PW(M(5, 6, 7), [None, None]), a="5 and 6/7",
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
        dict(stars=3, prompt="Jassim and Saad break apart 6 4/7. Who is right?",
             svg=row(lab(PWB(M(6, 4, 7), ["6", (4, 7)]), "Jassim"), lab(PWB(M(6, 4, 7), ["2", M(4, 4, 7)]), "Saad"), gap=60),
             work=choices(["Jassim", "Saad", "Both"]), a="Both. 6 + 4/7 = 6 4/7 and 2 + 4 4/7 = 6 4/7."),
        dict(stars=3, prompt="Break apart 2 5/8 in three different ways.", svg=row(PWB(M(2, 5, 8), [None, None], r=60), PWB(M(2, 5, 8), [None, None], r=60), PWB(M(2, 5, 8), [None, None], r=60), gap=40),
             a="For example: 2 + 5/8, 1 + 1 5/8, 2 1/8 + 4/8 (or 1 2/8 + 1 3/8)."),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 4 2/3 into a whole number and a fraction.", svg=PW(M(4, 2, 3), [None, None]), work="", a="4 and 2/3"),
        dict(wide=True, prompt="Complete.", svg=Q(M(2, 4, 5), "=", "1", "+", ("m", None, None, None)), work="", a="1 4/5"),
    ],
)

# ---------- Guide D (WRM Y4 Spring Block 3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 3 · Break apart a mixed number"
L["guide_url"] = "https://drive.google.com/file/d/18ZFs5OR7dhrPXAUuvtxbyhU0sXF3P2Bw/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A mixed number is a whole number and a fraction, and we can split it in more than one way: “3 2/5 = 3 + 2/5 = 1 + 2 2/5.”</p>
<div class="dnm"><b>Do not miss:</b> the fraction part keeps its denominator. When we split off some wholes, the rest of the wholes stay with the fraction.</div>
<h4>Key model</h4><p>Whole bars plus a part-shaded bar, and a part-whole model with mixed numbers.</p>
<h4>Avoid</h4><p>Improper fractions (W09). Do not write 3 2/5 = 3 + 2: the fraction is 2/5, not 2.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Part-whole with whole numbers: 52 = 50 + 2.</li><li>Count on past 1: 1 1/3.</li><li>Name 3/5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot fill a part-whole model with whole numbers, model 52 = 50 + 2 with base 10 blocks first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>break apart</b> = split a number into parts</li><li><b>whole number part</b> = the 2 in 2 3/4</li><li><b>fraction part</b> = the 3/4 in 2 3/4</li></ul>
<h4>Teacher words</h4><ul><li>“How many wholes? What fraction?”</li><li>“Take some wholes. What is left?”</li><li>“The fraction stays the same.”</li></ul>
<h4>Routine</h4><p>Count the whole bars, name the fraction, write the mixed number, then break it apart: whole + fraction, or some wholes + the rest.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read 2 3/5 from bars.</li><li>Split 3 1/4 into 3 and 1/4.</li><li>Split 4 2/5 two ways: 4 + 2/5 and 3 + 1 2/5.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 3 + 1 for 3 1/4:</b> “The fraction is 1/4.”</li><li><b>Writing 3 + 2/5 for 4 2/5:</b> “4 wholes. You took 3. How many wholes are left?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the whole number part, partner B says the fraction part; both say the full sentence.</p>
<h4>Watch for</h4><ul><li><b>Losing the fraction (3 2/5 = 1 + 2):</b> “Where did the 2/5 go?”</li><li><b>Mixing up which part is missing:</b> “Cover the part you know.”</li></ul>
<h4>If stuck</h4><p>Build the mixed number with fraction strips and physically move wholes into a second group.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: whole + fraction. Leave the other ways to break apart (★★★) until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 2/3 = 4 + 2/3. Shows: whole and fraction parts.</li><li>2 4/5 = 1 + 1 4/5. Shows: breaks apart the wholes.</li></ul>
<h4>Show call</h4><p>Lina writes 3 4/6 = 3 + 4. “Is Lina right?” (No. 3 4/6 = 3 + 4/6: the fraction part keeps its denominator.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is made of ___ wholes and ___.” “___ = ___ + ___.”</p><h4>Support</h4><p>Fraction strips, part-whole mats.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock face with hands and real coins.")
L["learn_guide"] = _gd(point="A mixed number = a whole number + a fraction. The wholes can be split in other ways too.",
                       ell="Pre-teach 3 words: break apart (break apart with hands), whole number part, fraction part (point to each part of 2 3/4).",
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
    _gd(point="★★★ Different ways to break apart, same amount.", student="“Both. 6 + 4/7 and 2 + 4 4/7 both make 6 4/7.”",
        steps="1. Add Jassim's parts: 6 4/7. 2. Add Saad's parts: 2 + 4 = 6 wholes and 4/7. 3. Both match.",
        tell="“Add the parts back together.”", ell="Frame: “___ is right because ___.”",
        tier2="Build 6 4/7 with strips and split it both ways.", watch="Choosing Jassim only. Response: “Add Saad's parts.”",
        reveals="Sees that a mixed number can be split in many ways. Skip if overloaded."),
    _gd(point="★★★ Make three ways to break apart.",
        steps="1. Whole + fraction: 2 + 5/8. 2. Split the wholes: 1 + 1 5/8. 3. Split the fraction: 2 1/8 + 4/8.",
        tell="“Split the wholes, or split the fraction.”", ell="Frame: “2 5/8 = ___ + ___.”",
        tier2="Give 2 whole strips and 5 eighths to move around.", watch="Parts that do not add to 2 5/8. Response: “Put the parts back together.”",
        reveals="Breaking apart in different ways, including splitting the fraction part."),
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
    Wm(wq("Count the money.", coins_svg([100, 50, 25, 10], grade="Grade 3"), "QR {B} and {B} dh"), "QR 1 and 85 dh",
       "Count the money: QR 1, 50 dh, 25 dh, 10 dh. QR ___ and ___ dh", "Money", "last term"),
    wcalc("456 + 238 =", "694", "Add and subtract", "last term"),
    Wm(wq("What time is it?", _clock(7, 45, r=120), "{B}:{B}"), "7:45",
       "What time does the clock show? ___:___", "Time", "last month"),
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
        dict(intro="In this problem we read a mixed number from bars.", tools=[FB(3, 1, 6), MF(3, 1, 6)],
             steps=["Count the full bars: 3 wholes.", "The last bar: 1 of 6 parts is shaded.", "Write 3 and 1 sixth."]),
        dict(intro="In this problem we complete two part-whole models.", tools=[PWT("3 1/2", [3, "?"]), PWT("1 7/9", ["?", "7/9"])],
             steps=["Model 1: the 3 is there. Write 1 half.", "Model 2: the 7 ninths is there. Write 1.", "Check: the parts make the whole."]),
        dict(intro="In this problem we find the missing whole or fraction.", tools=[MF(7, 1, 5), MF(8, 2, 9)],
             steps=["7 and 1 fifth = ? + 1 fifth: the whole is missing. Write 7.", "8 + ? = 8 and 2 ninths: the fraction is missing.", "Write 2 ninths."]),
        dict(intro="In this problem we take 3 wholes from 5 and 7 ninths.", tools=[PWT("5 7/9", [3, "?"]), FB(5, 7, 9)],
             steps=["5 wholes. Take 3 wholes.", "2 wholes are left.", "Keep the 7 ninths. Write 2 and 7 ninths."]),
        dict(intro="In this problem the missing part is a mixed number.", tools=[MF(4, 3, 4), FB(4, 3, 4), FB(5, 1, 3)],
             steps=["4 wholes − 3 wholes = 1 whole.", "Keep the 3 quarters: write 1 and 3 quarters.", "5 wholes − 2 wholes = 3 wholes.", "Keep the 1 third: write 3 and 1 third."]),
        dict(intro="In this problem we circle all the ways to make 3 and 5 eighths.", tools=[FB(3, 5, 8), MF(3, 5, 8)],
             point="Add the wholes, then add the eighths. A way is right when it makes 3 wholes and 5 eighths.",
             steps=["Look at one choice.", "Add the whole numbers.", "Add the eighths.", "Is it 3 and 5 eighths? Circle it.", "Check every choice."],
             tell="“Circle ALL the right ways. There is more than one.”",
             ell="Frame: “___ + ___ makes 3 and 5 eighths.”", tier2="Fraction bars: 3 whole bars and 5 eighths to move.",
             watch="Circling 1 + 3 and 5 eighths. Response: “1 + 3 wholes is 4 wholes. Is that 3?”"),
        dict(intro="In this problem we check Jassim's and Saad's ways to break apart.", tools=[FB(6, 4, 7), PWT("6 4/7", [2, "4 4/7"])],
             steps=["Add Jassim's parts: 6 + 4 sevenths = 6 and 4 sevenths.", "Add Saad's parts: 2 + 4 = 6 wholes, and 4 sevenths.", "Both make 6 and 4 sevenths. Circle Both."]),
        dict(intro="In this problem we break apart 2 and 5 eighths in three ways.", tools=[FB(2, 5, 8), MF(2, 5, 8)],
             steps=["Whole + fraction: 2 + 5 eighths.", "Split the wholes: 1 + 1 and 5 eighths.", "Split the fraction: 2 and 1 eighth + 4 eighths.", "Check: each way makes 2 and 5 eighths."]),
    ],
    "exit": [
        dict(intro="In this problem we split 4 and 2 thirds.", steps=["Whole number part: 4.", "Fraction part: 2 thirds.", "Write them in the parts."],
             tools=[PWT("4 2/3", ["?", "?"]), FB(4, 2, 3)]),
        dict(intro="In this problem 1 whole is one part.", steps=["2 and 4 fifths take 1 whole.", "1 whole and 4 fifths are left.", "Write 1 and 4 fifths."],
             tools=[PWT("2 4/5", [1, "?"]), FB(2, 4, 5)]),
    ],
}, WARM4, "In this lesson we will break apart a mixed number. We split it into a whole number and a fraction, and in other ways.",
   "Multiplication chart for 6 × 8; play coins; base 10 blocks for 456 + 238; a clock with hands.",
   learn=dict(intro="In this part we learn 3 words: break apart, whole number part, fraction part.",
              point="A mixed number is wholes plus a fraction, so we can split it at the wholes in many ways and the amount stays the same."))

# ---------- Visual / concrete support card for every problem (26 Nov); finish() turns any a/b in them into words ----------
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_SUP = {
    "prereq": [
        S(["Build 52 with 5 ten rods and 2 cubes.", "Move the 5 rods to one side: 50.", "The cubes are the other part: 2."],
          ["Draw 5 tens and 2 ones.", "Ring the tens: 50. Ring the ones: 2."],
          "“52 is 50 and 2. The parts make the whole.”", "Try 34 = 30 + ___ first.",
          [PWT(52, [50, "?"]), {"k": "bundles", "tens": 5, "ones": 2}]),
        S(["Lay 3 one-third strips under a whole strip: 1 whole.", "Add 1 more third strip.", "Say: 1 and 1 third."],
          ["Draw a number line from 0 to 2 in thirds.", "Jump 1 third at a time: 1 third, 2 thirds, 1, 1 and 1 third."],
          "“3 thirds make 1 whole. One more third is 1 and 1 third.”", "Count on in halves past 1 first.",
          [{"k": "numberline", "from": 0, "to": 2, "den": 3, "marks": [{"at": "1 1/3", "show": "?"}]}]),
        S(["Fold a paper strip into 5 equal parts.", "Color 3 parts.", "Say: 3 of 5 equal parts, 3 fifths."],
          ["Count all the parts: 5. That is the denominator.", "Count the shaded parts: 3. That is the numerator."],
          "“The denominator is how many equal parts in 1 whole. The numerator is how many we count.”", "Shade 1 part first: 1 fifth.",
          [{"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}]),
    ],
    "ido": [
        S(["Lay out 2 whole strips and 3 fifth strips.", "Count the wholes: 2. Count the fifths: 3.", "Say: 2 and 3 fifths."],
          ["Ring the 2 full bars: 2 wholes.", "Label the last bar: 3 fifths."],
          "“Full bars are wholes. The part-shaded bar is the fraction part.”", "Cover the last bar: how many wholes?",
          [FB(2, 3, 5), MF(2, 3, 5)]),
        S(["Build 3 and 1 quarter with 3 whole strips and 1 quarter strip.", "Slide the 3 wholes into one part.", "Slide the quarter into the other part."],
          ["Draw 3 full bars and 1 bar with 1 of 4 parts shaded.", "Write 3 under the full bars, 1 quarter under the last bar."],
          "“3 and 1 quarter means 3 wholes and 1 quarter. We split it at the wholes.”", "Partners: one holds the wholes, one holds the fraction.",
          [PWT("3 1/4", ["?", "?"]), FB(3, 1, 4)]),
        S(["Build 4 and 2 fifths with strips.", "Move all 4 wholes: 4 + 2 fifths.", "Now move only 3 wholes: 1 whole and 2 fifths stay."],
          ["Draw 4 full bars and 2 fifths.", "Ring 3 bars. Ring the rest: 1 and 2 fifths."],
          "“We moved the wholes. The amount did not change.”", "Try 2 and 1 third = 1 + ___ first.",
          [FB(4, 2, 5), PWT("4 2/5", [3, "?"])]),
    ],
    "wedo": [
        S(["Lay out 1 whole strip and 5 sixth strips.", "Count: 1 whole and 5 sixths."],
          ["Ring the full bar: 1.", "Count the shaded sixths in the last bar: 5."],
          "“1 full bar is 1 whole. 5 of 6 parts is 5 sixths.”", "Partner A counts wholes, partner B names the fraction.",
          [FB(1, 5, 6), MF(1, 5, 6)]),
        S(["Build 5 and 6 sevenths with 5 whole strips and 6 seventh strips.", "Put the wholes in one part, the sevenths in the other."],
          ["Underline the 5 in one color, the 6 sevenths in another.", "Write each in its own circle."],
          "“The big number is the wholes. The fraction is the part less than 1.”", "Cover the fraction with a finger, read the whole.",
          [PWT("5 6/7", ["?", "?"]), FB(5, 6, 7)]),
        S(["Build 6 and 5 eighths with strips.", "Take the 6 wholes away: 5 eighths are left.", "Build 4 and 1 third: take the 4 wholes, 1 third is left."],
          ["Cover the part you know with a finger.", "Write what is left."],
          "“Both sides of = are the same amount. What is missing: the whole or the fraction?”", "Do the second one first: 4 + ___ = 4 and 1 third.",
          [MF(6, 5, 8), MF(4, 1, 3)]),
        S(["Build 3 and 2 fifths with strips.", "Move 1 whole away.", "Count what stays: 2 wholes and 2 fifths."],
          ["Draw 3 full bars and 2 fifths.", "Cross out 1 bar. Write what is left."],
          "“We took 1 whole. 2 wholes stay with the 2 fifths.”", "Act it out: give 1 whole strip to a partner.",
          [PWT("3 2/5", [1, "?"]), FB(3, 2, 5)]),
    ],
    "youdo": [
        S(["Lay out 3 whole strips and 1 sixth strip.", "Count: 3 wholes and 1 sixth."],
          ["Ring the 3 full bars.", "Count the parts in the last bar: 6. Shaded: 1."],
          "“3 full bars, so 3 wholes. 1 of 6 parts, so 1 sixth.”", "Cover the last bar: how many wholes?",
          [FB(3, 1, 6), MF(3, 1, 6)]),
        S(["Build 3 and 1 half. Take the 3 wholes: 1 half is left.", "Build 1 and 7 ninths. Take the 7 ninths: 1 whole is left."],
          ["Cover the part that is given.", "Write what is left in the empty part."],
          "“A mixed number is wholes and a fraction. One part is given. The other part is what is left.”", "Do model 1 with real strips first.",
          [PWT("3 1/2", [3, "?"]), PWT("1 7/9", ["?", "7/9"])]),
        S(["Build 7 and 1 fifth. Which part is the 1 fifth? The rest is 7.", "Build 8 and 2 ninths. Take 8 wholes: 2 ninths are left."],
          ["Underline the whole number part in blue, the fraction in red.", "Write the missing color in the box."],
          "“The = sign means the same amount on both sides.”", "Say it: “7 and 1 fifth is 7 and 1 fifth.”",
          [MF(7, 1, 5), MF(8, 2, 9)]),
        S(["Build 5 and 7 ninths with strips.", "Move 3 wholes away.", "Count what stays: 2 wholes and 7 ninths."],
          ["Draw 5 bars and 7 ninths.", "Cross out 3 bars. Write what is left."],
          "“The fraction stays with the wholes that are left.”", "Try 5 and 7 ninths = 4 + ___ first.",
          [PWT("5 7/9", [3, "?"]), FB(5, 7, 9)]),
        S(["Build 4 and 3 quarters. Move 3 wholes: 1 and 3 quarters stay.", "Build 5 and 1 third. Move 2 wholes: 3 and 1 third stay."],
          ["Draw the bars. Cross out the wholes that are given.", "Write the wholes and the fraction that are left."],
          "“Take away the wholes we know. The rest is the missing part, fraction and all.”", "Write the wholes first, then the fraction.",
          [MF(4, 3, 4), MF(5, 1, 3)]),
        S(["Build 3 and 5 eighths with strips.", "Build each choice with strips.", "Does it match 3 and 5 eighths? Circle it."],
          ["For each choice, add the wholes, then the eighths.", "Write the total under it."],
          "“A right way makes 3 wholes and 5 eighths. Count wholes, then eighths.”", "Check 1 + 3 and 5 eighths first: 4 wholes.",
          [FB(3, 5, 8), MF(3, 5, 8)]),
        S(["Build 6 and 4 sevenths with strips.", "Split it like Jassim: 6 and 4 sevenths.", "Put it back. Split it like Saad: 2 and 4 and 4 sevenths."],
          ["Draw Jassim's parts and Saad's parts.", "Add each: both make 6 and 4 sevenths."],
          "“Different parts can make the same whole. Add the parts to check.”", "Partners: one is Jassim, one is Saad. Build and compare.",
          [FB(6, 4, 7), PWT("6 4/7", [2, "4 4/7"])]),
        S(["Build 2 and 5 eighths with 2 whole strips and 5 eighth strips.", "Split it 3 ways: move wholes, or move some eighths.", "Write each way."],
          ["Draw 2 bars and 5 eighths.", "Ring the parts a different way each time."],
          "“We can split the wholes or the fraction. The total stays 2 and 5 eighths.”", "Find 2 ways first: 2 + 5 eighths and 1 + 1 and 5 eighths.",
          [FB(2, 5, 8), MF(2, 5, 8)]),
    ],
    "exit": [
        S(["Build 4 and 2 thirds with strips.", "Put the wholes in one part, the thirds in the other."],
          ["Draw 4 bars and 2 thirds.", "Write 4 and 2 thirds in the circles."],
          "“Wholes in one part. The fraction in the other.”", "Read the mixed number aloud: 4 and 2 thirds.",
          [PWT("4 2/3", ["?", "?"]), FB(4, 2, 3)]),
        S(["Build 2 and 4 fifths with strips.", "Move 1 whole away.", "Count what stays: 1 and 4 fifths."],
          ["Draw 2 bars and 4 fifths.", "Cross out 1 bar. Write what is left."],
          "“We took 1 whole. 1 whole and the 4 fifths stay.”", "Try 2 and 4 fifths = 2 + ___ first.",
          [PWT("2 4/5", [1, "?"]), FB(2, 4, 5)]),
    ],
}
for _k, _sl in _SUP.items():
    assert len(_sl) == len(L[_k]), _k
    for _p, _s in zip(L[_k], _sl):
        _p["guide"] = _gd(**dict(getattr(_p["guide"], "kw", {}) or {}, support=_s))

# ---------- Warm-up teacher wording and tools, one per warm4 box (26 Nov) ----------
L["warm4_guides"] = [
    _gd(intro="In this box we multiply: 6 × 8.",
       steps=["Find 8 × 6 or 6 × 8 on the chart.", "Or count in 8s: 8, 16, 24, 32, 40, 48.", "Write 48."],
       tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
       point="6 × 8 is 6 groups of 8. We know the 8 times table: 6 × 8 = 48.",
       ell="Frame: “6 groups of 8 is ___.”", tier2="Count in 8s on the fingers, one finger for each group.",
       watch="Writing 14 (adding). Response: “6 groups of 8, not 6 and 8.”",
       support=dict(concrete=["Make 6 groups of 8 counters.", "Count in 8s: 8, 16, 24, 32, 40, 48."],
                    visual=["Draw an array: 6 rows of 8 dots.", "Count each row in 8s."],
                    say="“Multiply means equal groups. 6 groups of 8 is 48.”", ideas="Start from 5 × 8 = 40, then 1 more 8.",
                    tools=[{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 8, "total": 48}])),
    _gd(intro="In this box we count money: QR 1, 50 dirhams, 25 dirhams, 10 dirhams.",
       steps=["Start with QR 1.", "Count on 0.50: QR 1.50.", "Count on 0.25: QR 1.75.", "Count on 0.10: QR 1.85."],
       tools=[{"k": "coins", "coins": [100, 50, 25, 10], "price": "QR 1.85"}],
       point="Start with the biggest value, then count on. 100 dirhams make QR 1.",
       ell="Frame: “The total is QR ___.”", tier2="Touch each coin as you count on.",
       watch="Writing QR 4 (counting the coins). Response: “Read the value on each coin.”",
       support=dict(concrete=["Lay out play money: QR 1, 0.50, 0.25, 0.10.", "Count on from the biggest: 1, 1.50, 1.75, 1.85."],
                    visual=["Draw the coins in a row, biggest first.", "Write the running total under each one."],
                    say="“Each coin has a value. We count the value, not the coins.”", ideas="First count only QR 1 and 0.50: QR 1.50.",
                    tools=[{"k": "coins", "coins": [100, 50, 25, 10], "price": "QR 1.85"}])),
    _gd(intro="In this box we add: 456 + 238.",
       steps=["Ones: 6 + 8 = 14. Write 4, exchange 10 ones for 1 ten.", "Tens: 5 + 3 + 1 = 9.", "Hundreds: 4 + 2 = 6.", "Write 694."],
       tools=[{"k": "column", "op": "+", "a": 456, "b": 238}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 456}],
       point="Add the ones first. 14 ones is 1 ten and 4 ones, so we exchange.",
       ell="Frame: “6 ones + 8 ones = ___ ones.”", tier2="Line up the digits on a place value chart first.",
       watch="Writing 6814 or 684 (no exchange). Response: “14 ones: is that more than 9? Exchange 10 ones for 1 ten.”",
       support=dict(concrete=["Build 456 and 238 with base 10 blocks.", "Put the ones together: 14. Exchange 10 ones for 1 ten.", "Count: 6 hundreds, 9 tens, 4 ones."],
                    visual=["Draw place value counters for both numbers.", "Ring 10 ones and draw 1 ten.", "Count each place: 694."],
                    say="“We cannot write 14 in the ones place. 10 ones make 1 ten.”", ideas="Try 456 + 233 first: no exchange.",
                    tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 456}, {"k": "column", "op": "+", "a": 456, "b": 238}])),
    _gd(intro="In this box we read the time on a clock.",
       steps=["The short hand is the hour. It is past 7.", "The long hand is on the 9: 45 minutes.", "Write 7:45."],
       tools=[{"k": "clock", "time": "7:45"}],
       point="The short hand shows the hour it has passed. The long hand counts minutes in 5s.",
       ell="Frame: “It is ___ : ___.”", tier2="Count in 5s around the clock to the long hand.",
       watch="Writing 8:45 or 9:07. Response: “The short hand has not reached 8. The long hand shows the minutes.”",
       support=dict(concrete=["Use a clock with hands. Set it to 7:00.", "Move the long hand round in 5s to the 9: 45 minutes."],
                    visual=["Write 5, 10, 15 … next to the numbers on the clock.", "Stop at the long hand: 45."],
                    say="“The long hand goes all the way around in 60 minutes. On the 9 it is 45 minutes past.”", ideas="Read 7:30 first.",
                    tools=[{"k": "clock", "time": "7:45"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
finish(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Mixed numbers are Grade 4 (4.NF.B.3b-c)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
