"""G3 · Estimate on a number line to 10,000.
Sources: WRM Y4 Autumn Block 1 Step 10 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Number lines are redrawn large: the midpoint is a tall red mark
labeled 'halfway' (rline, defs/_g3_rounding.py); marked lines use nline (defs/_g3_place_value.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_place_value import nline, write
from defs._g3_rounding import rline

W = 720
H = dict(W=380, fs=22)
CLOSER = f'<p class="frame">{BOX} is closer to {BOX} than {BOX}.</p>'
ABOUT = f'<p class="frame">It is about {BOX}</p>'

L = dict(
    id="G3_Estimate_on_a_number_line_to_10000", warm_h=30, check_h=48,
    tools=["numberline", "pvchart", "flat"],
    grade="Grade 3",
    title="Estimate on a number line to 10,000",
    ican="I can use the midpoint to estimate numbers on a number line to 10,000.",
    ccss="3.NBT.A.1",
    wrm="WRM Year 4 · Autumn Block 1 · Step 10",
    warm_domains=["Fractions", "Time", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'<p class="big">2/8 + 5/8 = {SBOX}</p>', a="7/8", slide="2/8 + 5/8 = ___"),
             high=dict(q=f'Circle the <b>bigger</b> fraction.{choices(["3/5", "3/10"])}', a="3/5", slide="Which is bigger: 3/5 or 3/10?")),
        dict(low=dict(q=f'Half past 2.<p class="big">2:{SBOX}</p>', a="30", slide="Half past 2 = 2:___"),
             high=dict(q=f'Quarter to 10.<p class="big">9:{SBOX}</p>', a="45", slide="Quarter to 10 = 9:___")),
        dict(low=dict(q=f'<p class="big">8 × 3 = {SBOX}</p>', a="24", slide="8 × 3 = ___"),
             high=dict(q=f'<p class="big">63 ÷ 9 = {SBOX}</p>', a="7", slide="63 ÷ 9 = ___")),
        dict(low=dict(q=f'<p class="big">QR 1 = {SBOX} dirhams</p>', a="100", slide="QR 1 = ___ dirhams"),
             high=dict(q=f'<p class="big">QR 1 = {SBOX} dirhams</p>', a="100", slide="QR 1 = ___ dirhams")),
    ],
    prereq=[
        dict(q=f'<p class="big">1,000 ÷ 2 = {SBOX}</p>', a="500", slide="1,000 ÷ 2 = ___"),
        dict(q=f'<p class="big">10,000 ÷ 2 = {SBOX}</p>', a="5,000", slide="10,000 ÷ 2 = ___"),
        dict(q=f'<p class="big">¼ of 100 = {SBOX}</p>', a="25", slide="¼ of 100 = ___"),
    ],
    intro=dict(
        vocab=[("midpoint", "the halfway mark"), ("estimate", "a sensible “about” number"), ("closer", "nearer to")],
        svg=rline(0, 10000, 4, labels="all"),
        rule="Find the midpoint first (end ÷ 2). Then the quarter marks. Which mark is it closest to? Say an “about” number.",
        stem="The midpoint is ___. ___ is closer to ___ than ___.",
    ),
    ido=[
        dict(wide=True, prompt="What is the midpoint of the number line?", svg=rline(0, 100, 2, labels=[0, 100], half_box=True),
             work=f'<p class="frame">100 ÷ 2 = {BOX}</p>', a="50 (100 ÷ 2)",
             notes="DO: Fold a paper strip labeled 0 and 100 in half. SAY: 'The fold is the midpoint. It is halfway. 100 ÷ 2 = 50.' Students say: 'The midpoint of the number line is 50.' SAY: 'Bigger lines work the same way: end ÷ 2.'"),
        dict(wide=True, prompt="Estimate the number the arrow is pointing to.", svg=nline(0, 10000, 10, labels=[0, 5000, 10000], arrows=[(1500, None)], W=W),
             work=ABOUT, a="about 1,500 (halfway between 1,000 and 2,000)",
             notes="ASK: 'What is each interval?' (1,000). Count the jumps: 1,000. 'The arrow is past 1,000 but not at 2,000. It is about halfway.' Half of 1,000 is 500, so about 1,500. SAY: 'We need about, not exactly.'"),
        dict(wide=True, prompt="Talal says the arrow is pointing to 6,500. Estimate the number.", svg=nline(0, 10000, 5, labels="all", arrows=[(7000, None)], W=W),
             work=ABOUT, a="7,000. Each interval is 2,000, not 1,000, so Talal is wrong.",
             notes="ASK: 'How many intervals?' (5). '10,000 ÷ 5?' (2,000). The arrow is halfway between 6,000 and 8,000. Half of 2,000 is 1,000: 7,000. SAY: 'Talal thought each step was 1,000. Check the interval first.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Draw an arrow to estimate 4,500.", svg=write(rline(0, 10000, 4, labels="all")),
             work=f'<p class="frame">4,500 is closer to {BOX} than {BOX}.</p>', a="Just left of the midpoint. 4,500 is closer to 5,000 than 2,500.",
             notes="ASK: 'Is 4,500 more or less than the midpoint?' (less, so left). 'Is it nearer 5,000 or 2,500?' Partners point, then draw the arrow just before 5,000. Choral: '4,500 is closer to 5,000 than 2,500.'"),
        dict(wide=True, prompt="Draw an arrow to estimate 7,300.", svg=write(rline(0, 10000, 4, labels="all")),
             work=f'<p class="frame">7,300 is closer to {BOX} than {BOX}.</p>', a="Just left of 7,500. 7,300 is closer to 7,500 than 5,000.",
             notes="ASK: 'Left or right of the midpoint?' (right). 'Which quarter mark is it near?' (7,500). Students draw the arrow a little before 7,500 and say the stem to a partner."),
        dict(wide=True, prompt="Match the numbers to the arrows A, B and C.", svg=nline(0, 10000, 1, labels=[0, 5000, 10000], extra_marks=[5000], arrows=[(1200, "A"), (2900, "B"), (9900, "C")], W=W),
             work=choices(["9,900", "2,900", "1,200"]) + f'<p class="frame">A = {SBOX} B = {SBOX} C = {SBOX}</p>', a="A = 1,200 · B = 2,900 · C = 9,900",
             notes="ASK: 'Which number is very close to 10,000?' (9,900: C). 'A and B are both before the midpoint. Which is smaller?' (1,200: A). Partners agree, then write."),
        dict(prompt="What is the end point of the number line?", svg=nline(0, 8000, 2, labels=[0, 4000], **H),
             work=f'<p class="frame">4,000 + 4,000 = {BOX}</p>', a="8,000 (4,000 is the midpoint)",
             notes="ASK: 'Where is 4,000?' (in the middle). 'So 4,000 is the midpoint. Halfway to the end is 4,000. The end is 4,000 + 4,000.' SAY: 'Not every line ends at 10,000.'"),
    ],
    youdo=[
        dict(stars=1, prompt="What is the midpoint of the number line?", svg=rline(0, 1000, 2, labels=[0, 1000], half_box=True, W=440), work="", a="500"),
        dict(stars=1, prompt="Estimate the number the arrow is pointing to.", svg=nline(0, 10000, 10, labels=[0, 10000], arrows=[(3000, None)], **H), work=ABOUT, a="about 3,000"),
        dict(stars=1, prompt="Left or right of the midpoint? Circle.", svg=rline(0, 10000, 2, labels="all", W=440),
             work=f'<p class="frame">3,000: <span class="pick">left</span> <span class="pick">right</span></p><p class="frame">9,000: <span class="pick">left</span> <span class="pick">right</span></p>',
             a="3,000: left · 9,000: right"),
        dict(stars=2, prompt="Estimate the numbers the arrows are pointing to.", svg=nline(6000, 7000, 10, labels=[6000, 7000], arrows=[(6250, None), (6800, None)], **H),
             work="", a="about 6,250 · about 6,800"),
        dict(stars=2, prompt="Draw arrows to estimate 3,450 and 3,900.", svg=write(rline(3000, 4000, 2, labels="all", W=440)),
             work="", a="3,450: just left of 3,500 · 3,900: very close to 4,000"),
        dict(stars=2, prompt="Estimate the values of A, B and C.", svg=nline(0, 10000, 1, labels=[0, 5000, 10000], extra_marks=[5000], arrows=[(1000, "A"), (7000, "B"), (9900, "C")], **H),
             work=f'<p class="frame">A ≈ {SBOX}</p><p class="frame">B ≈ {SBOX}</p><p class="frame">C ≈ {SBOX}</p>', a="about A = 1,000 · B = 7,000 · C = 9,900 (accept close estimates)"),
        dict(stars=3, prompt="Saad says the arrow points to about 900. Hamad says about 9,000. Who has the better estimate?", svg=nline(0, 10000, 1, labels=[0, 5000, 10000], extra_marks=[5000], arrows=[(9000, "")], **H),
             work=f'<p class="frame"><span class="pick">Saad</span> <span class="pick">Hamad</span></p>', a="Hamad. The arrow is past the midpoint 5,000 and nearly at 10,000, so it is about 9,000. 900 would be near 0."),
        dict(stars=3, prompt="3,000 is the midpoint. What is the end point?", svg=nline(0, 6000, 2, labels=[0, 3000], **H),
             work=f'<p class="frame">The end point is {BOX}</p>', a="6,000 (3,000 + 3,000)"),
    ],
    exit=[
        dict(wide=True, prompt="What is the midpoint? Draw an arrow to about 7,500.", svg=rline(0, 10000, 2, labels=[0, 10000], half_box=True, W=440),
             work="", a="Midpoint 5,000. 7,500 is halfway between 5,000 and 10,000."),
        dict(wide=True, prompt="Is the arrow closer to 5,000 or 10,000? Estimate the number.", svg=nline(0, 10000, 2, labels="all", arrows=[(6000, "")], **H),
             work=ABOUT, a="Closer to 5,000. About 6,000."),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 10 · Estimate on a number line to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1prnPkz3nFVzk_Q84LwHTaedBE0MKaWBW/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number can be placed approximately on a number line by finding the midpoint first, then the quarter points: “The midpoint of the number line is ___. ___ is closer to ___ than ___.”</p>
<div class="dnm"><b>Do not miss:</b> find the midpoint first (end ÷ 2), then the quarter points, to estimate. An estimate, not an exact value.</div>
<h4>Key model</h4><p>A 0 to 10,000 line folded: midpoint 5,000, then quarters 2,500 and 7,500.</p>
<h4>Avoid</h4><p>Demanding a precise answer, or treating this as rounding (that comes later).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, times, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Halve: 1,000 ÷ 2 = 500.</li><li>Halve: 10,000 ÷ 2 = 5,000.</li><li>A quarter: ¼ of 100 = 25.</li></ul>
<div class="dnm"><b>Gate:</b> if halving multiples of 1,000 is shaky, stop. Secure 10,000 ÷ 2 = 5,000 and 5,000 ÷ 2 = 2,500 before estimating: every midpoint depends on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>midpoint</b> = the halfway mark</li><li><b>estimate</b> = a sensible “about” answer</li><li><b>closer</b> = nearer to</li></ul>
<h4>Teacher words</h4><ul><li>“What is the midpoint of the number line?”</li><li>“How does the midpoint help you place the number?”</li><li>“Which mark is the arrow close to? Is it more or less than that?”</li><li>“How accurate does your estimate need to be?”</li></ul>
<h4>Routine</h4><p>Read the ends, fold to the midpoint, “nearer this end or the middle?”, say an “about” number, justify.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the end points.</li><li>Find the midpoint (end ÷ 2) and mark it.</li><li>Halve each half for the quarter points (2,500 and 7,500).</li><li>Ask: nearer which end or the middle?</li><li>Say the stem, then an “about” number.</li></ol>
<h4>Watch for</h4><ul><li><b>Wants the exact value:</b> “We only need about where it sits.”</li><li><b>Assumes every interval is 1,000:</b> “How many intervals? 10,000 ÷ 5 = 2,000 each.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the midpoint and the nearer mark; partner B says “___ is closer to ___ than ___”; swap.</p>
<h4>Watch for</h4><ul><li><b>Assumes the end is 10,000:</b> “If 4,000 is the middle, what is the end?”</li><li><b>No midpoint marked:</b> “Fold it: find 5,000 first.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Nearer 5,000 or nearer 10,000?” before an open estimate.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Accept any sensible estimate.</p>
<h4>Skip if overloaded</h4><p>Protect: mark the midpoint, left or right of it, estimate an arrow. Leave the ★★★ Saad and Hamad and the end point problems until midpoint estimating is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Midpoint of 0 to 10,000 is 5,000; 7,500 is halfway between 5,000 and 10,000. Shows: midpoint and quarter point.</li><li>An arrow just past the middle is closer to 5,000: about 6,000. Shows: “closer” reasoning and an estimate.</li></ul>
<h4>Show call</h4><p>Mo says an arrow is about 10, Talal says about 1,000. “Who is sensible? Why?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The midpoint is ___. ___ is closer to ___ than ___.”</p><h4>Support</h4><p>A paper strip 0 to 10,000 to fold for the midpoint and quarters.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock face and real coins.")
for p, g in zip(L["prereq"], [
    _gd(point="Halve 1,000: 500.", say="“Half of 1,000?”", ell="Teach “half = 2 equal parts”. Gesture: cut the air in two.", tier2="Share 10 hundred flats into 2 groups.",
        watch="Answering 50. Response: “500 + 500 = 1,000.”"),
    _gd(point="Halve 10,000: 5,000.", say="“Half of 10 thousands is 5 thousands.”", ell="Frame: “Half of ___ is ___.”", tier2="Use 10 thousand cubes shared into 2 groups.",
        watch="Answering 500. Response: “How many thousands in each half?”", stuck="Gate: secure 10,000 ÷ 2 and 5,000 ÷ 2 before estimating."),
    _gd(point="A quarter: ¼ of 100 = 25.", say="“Halve, then halve again.”", ell="Teach “quarter = 4 equal parts”.", tier2="Fold a 0 to 100 strip twice.",
        watch="Answering 4 or 50. Response: “Half of 100 is 50. Half of 50 is…?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Find the midpoint first, then the quarter points, then say an “about” number.",
                       ell="Pre-teach 3 words only: midpoint, estimate, closer. Point to the red halfway mark as you say “midpoint”.",
                       student="“The midpoint is ___. ___ is closer to ___ than ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model with a paper strip: fold it to show the midpoint, fold again for the quarters. Keep the folded strip visible.")
for p, g in zip(L["ido"], [
    _gd(point="Midpoint = end ÷ 2, on a small line first: 100 ÷ 2 = 50.", say="“The fold is the midpoint. 100 ÷ 2 = 50.”", student="“The midpoint of the number line is 50.”",
        ell="Point to the red halfway mark; students echo “midpoint, halfway”.", tier2="Fold a real strip labeled 0 and 100.", watch="Writing 5 or 10. Response: “Half of 100. 50 + 50 = 100.”"),
    _gd(point="Estimate between marks: about halfway between 1,000 and 2,000, so about 1,500.", say="“Past 1,000, not yet 2,000. About halfway.”",
        student="“It is about 1,500.”", ell="Teach “about” with a gesture (wobbling hand).", tier2="Cover all but 1,000 to 2,000.",
        watch="Wanting the exact number. Response: “We only need about. 1,400 or 1,600 is fine too.”"),
    _gd(point="Check the interval first: 10,000 ÷ 5 = 2,000, so the arrow is 7,000, not Talal's 6,500.", say="“How many intervals? 10,000 ÷ 5.”",
        ell="Frame: “Each interval is ___. Talal is wrong because ___.”", tier2="Label every mark in pencil: 2,000, 4,000 …",
        watch="Agreeing with Talal (counting in 1,000s). Response: “Count the gaps and divide first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="4,500 is less than the midpoint, and closer to 5,000 than 2,500.", say="“Left or right of the midpoint? Nearer 5,000 or 2,500?”", student="“4,500 is closer to 5,000 than 2,500.”",
        ell="Point first, then say the stem with a partner.", tier2="Forced choice: “Nearer 5,000 or 2,500?”", watch="Placing 4,500 near 4 or 450 near 0. Response: “4,500 is nearly 5,000.”"),
    _gd(point="7,300 is right of the midpoint, closer to 7,500.", say="“Which quarter mark is it near?”", ell="Partner A points, partner B says the stem.",
        tier2="Shade the 5,000 to 7,500 section first.", watch="Placing it after 7,500. Response: “Is 7,300 more or less than 7,500?”"),
    _gd(point="Use the midpoint and the end to match: 9,900 is nearly 10,000.", say="“Which number is very close to the end?”", ell="Read the three numbers aloud first.",
        tier2="Start with C (the easiest), then A and B.", watch="Swapping A and B. Response: “Which is smaller, 1,200 or 2,900? Smaller is further left.”"),
    _gd(point="The end point is not always 10,000: the midpoint 4,000 means the end is 8,000.", say="“If 4,000 is the middle, what is the end?”", ell="Frame: “The midpoint is ___, so the end is ___.”",
        tier2="Fold a strip: the fold is 4,000.", watch="Writing 10,000. Response: “Look at the labels: 4,000 is in the middle.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Midpoint of 0 to 1,000 is 500.", steps="1. Read the end: 1,000. 2. Halve it: 1,000 ÷ 2. 3. Write it in the red box.", tell="“The red mark is halfway.”",
        ell="Say: “The midpoint is ___.”", tier2="Fold a strip labeled 0 and 1,000.", watch="Writing 50. Response: “500 + 500 = 1,000.”"),
    _gd(point="Count the jumps of 1,000 to estimate.", steps="1. Each interval: 10,000 ÷ 10 = 1,000. 2. Count the jumps to the arrow. 3. Say an “about” number.",
        tell="“Count the gaps from 0.”", ell="Frame: “It is about ___.”", tier2="Touch each mark and count in 1,000s.", watch="Writing 3. Response: “Each jump is 1,000.”"),
    _gd(point="Less than the midpoint is left; more is right.", steps="1. The midpoint is 5,000. 2. Is the number less or more? 3. Less: left. More: right.",
        tell="“Compare with 5,000 first.”", ell="Gesture left and right as you say the words.", tier2="Write 5,000 big over the red mark.", watch="Mixing up left and right. Response: “Small numbers live on the left.”"),
    _gd(point="★★ A zoomed line: 6,000 to 7,000 in 100s.", steps="1. Each interval: 100. 2. Find the mark before the arrow. 3. Add about half a jump if it is between marks.",
        tell="“The line starts at 6,000.”", ell="Frame: “It is about ___.”", tier2="Label 6,500 lightly first.", watch="Reading 250 and 800. Response: “Start at 6,000.”"),
    _gd(point="★★ Use the midpoint 3,500 to place numbers.", steps="1. Midpoint: 3,500. 2. 3,450: a little less, so just left. 3. 3,900: nearly 4,000.",
        tell="“Is it more or less than 3,500?”", ell="Say: “3,450 is closer to 3,500 than 3,000.”", tier2="Forced choice for each: “Nearer 3,500 or 4,000?”",
        watch="Placing 3,450 halfway between 3,000 and 3,500. Response: “3,450 is only 50 less than 3,500.”"),
    _gd(point="★★ Estimate with only the midpoint marked.", steps="1. Find 5,000. 2. Halfway to each end is 2,500 and 7,500. 3. Estimate each arrow.",
        tell="“Any close answer is good.”", ell="Frame: “A is about ___.”", tier2="Draw the quarter marks lightly first.", watch="Exact-answer anxiety. Response: “About is fine.”",
        reveals="Uses the midpoint and quarters to estimate."),
    _gd(point="★★★ Is the estimate sensible? 900 would be near 0, not near 10,000.", steps="1. Find the midpoint 5,000. 2. Is the arrow left or right of it? 3. Where would 900 be? Where would 9,000 be? 4. Choose and explain.",
        tell="“Think: is the arrow near 0 or near 10,000?”", student="“Hamad is sensible. The arrow is nearly at 10,000.”", ell="Frame: “___ is sensible because ___.”",
        tier2="Forced choice first: “Is the arrow nearer 0 or nearer 10,000?”", watch="Choosing Saad because 900 and 9,000 look alike. Response: “Is 900 more or less than the midpoint 5,000?”", reveals="Sense of size on the line."),
    _gd(point="★★★ The midpoint tells you the end: 3,000 + 3,000 = 6,000.", steps="1. 3,000 is the midpoint. 2. The end is double: 3,000 + 3,000.",
        tell="“The end is not always 10,000.”", ell="Frame: “The midpoint is ___, so the end is ___.”", tier2="Fold a strip with the fold labeled 3,000.",
        watch="Writing 10,000 or 4,000. Response: “The middle is 3,000. Same again to the end.”", reveals="Reasoning from the midpoint. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Midpoint 5,000; 7,500 is halfway between 5,000 and 10,000.", ell="Read the question aloud.", tier2="Allow a strip to fold.",
        watch="Arrow at 7,500 drawn near 7 or at the end. Response: “Halfway between the middle and the end.”", reveals="Midpoint and quarter point."),
    _gd(point="Just past the middle: closer to 5,000, about 6,000.", ell="Frame: “It is closer to ___. It is about ___.”", tier2="Forced choice first: 5,000 or 10,000.",
        watch="Writing 10,000 because it is past the middle. Response: “Just past the middle is nearer the middle.”", reveals="“Closer” reasoning and an estimate."),
]): p["guide"] = g

# ---------- Year build upgrade (yb12, 24 Nov rules): spaced 4-box warm-up, student line, Introduce / How to do it /
# Tools on every note, Qatari money. The notes above stay; upgrade() adds the new parts in the _gd format.
from lessons import coins_svg, notes_svg
from defs._yb12 import upgrade_all, bar10


def _nl(lo, hi, step, marks=(), labels=None):
    d = {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": labels or [lo, (lo + hi) // 2, hi]}
    if marks: d["marks"] = list(marks)
    return [d]


L["warm"][3] = dict(low=dict(q=f'Find the total.{notes_svg([5, 1, 1])}', a="QR 7", slide="Find the total."),
                    high=dict(q=f'Find the total.{notes_svg([5, 1, 1])}', a="QR 7", slide="Find the total."))
L["warm_domains"] = ["Multiply", "Time", "Fractions", "Money"]
L["warm4"] = [
    dict(q='<p class="big">9 × 3 =</p>', a="27", slide="9 × 3 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Write the time.<div class="vis">{svg.clock(9, 45, r=70)}</div><p class="frame">{BOX} : {BOX}</p>', a="9:45 (quarter to 10)",
         slide="Write the time.", strand="Time", when="last term", calc=False),
    dict(q=f'Write the fraction that is <b>not</b> shaded.<div class="vis">{bar10(6, w=260, h=50)}</div><p class="frame">{BOX}</p>', a="4/10",
         slide="Write the fraction that is not shaded. (6 of 10 equal parts are shaded)", strand="Fractions", when="last month", calc=False),
    dict(q=f'Find the total.<div class="vis">{coins_svg([100, 100, 25, 10], grade="Grade 3")}</div><p class="frame">QR {BOX} and {BOX} dh</p>', a="QR 2 and 35 dh",
         slide="Find the total: QR 1, QR 1, 25 dh and 10 dh. QR ___ and ___ dh", strand="Money", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find the midpoint of a number line. We will use it to estimate numbers to 10,000."
L["guide"]["Warm-up"] = "<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, time, fractions, money.</p>"
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a clock, fraction strips and play money (QR notes, coins) ready.")
L["learn_guide"] = L["learn_guide"].replace("<h4>Teaching point</h4>", "<h4>Introduce</h4><p>In this part we learn to use the midpoint to estimate.</p><h4>Teaching point</h4>", 1)
SE = ["Read the start and the end.", "Find the midpoint: end ÷ 2.", "Is it left or right of the midpoint?", "Say an “about” number."]
SD = ["Find the midpoint and the quarter marks.", "Left or right of the midpoint?", "Which mark is it closest to?", "Draw the arrow there."]
upgrade_all(L, "prereq", [
    ("In this problem we halve 1,000.", ["Half of 10 is 5.", "Half of 10 hundreds is 5 hundreds.", "Write 500."], _nl(0, 1000, 100, [500])),
    ("In this problem we halve 10,000.", ["Half of 10 is 5.", "Half of 10 thousands is 5 thousands.", "Write 5,000."], _nl(0, 10000, 1000, [5000])),
    ("In this problem we find 1 quarter of 100.", ["Half of 100 is 50.", "Half of 50 is 25.", "Write 25."], _nl(0, 100, 25, [25], labels="all")),
])
upgrade_all(L, "ido", [
    ("In this problem we find the midpoint of a 0 to 100 line.", ["Fold the line in half.", "The fold is the midpoint.", "100 ÷ 2 = 50."], _nl(0, 100, 10, [50])),
    ("In this problem we estimate where the arrow points.", ["Each interval is 1,000.", "The arrow is between 1,000 and 2,000.", "It is about halfway: about 1,500."], _nl(0, 10000, 1000, [1500])),
    ("In this problem we check Talal. Talal says 6,500.", ["Count the intervals: 5.", "10,000 ÷ 5 = 2,000 each.", "The arrow is halfway between 6,000 and 8,000: 7,000."], _nl(0, 10000, 2000, [7000], labels="all")),
])
upgrade_all(L, "wedo", [
    ("In this problem we draw an arrow to about 4,500.", SD, _nl(0, 10000, 2500, [4500], labels="all")),
    ("In this problem we draw an arrow to about 7,300.", SD, _nl(0, 10000, 2500, [7300], labels="all")),
    ("In this problem we match 3 numbers to 3 arrows.", ["Find the midpoint: 5,000.", "Which number is near 10,000? C.", "Which is smallest? A.", "Write each number."], _nl(0, 10000, 1000, [1200, 2900, 9900])),
    ("In this problem we find the end of the line.", ["4,000 is the midpoint.", "The end is 2 × 4,000.", "4,000 + 4,000 = 8,000."], _nl(0, 8000, 1000, [4000])),
])
upgrade_all(L, "youdo", [
    ("In this problem we find the midpoint of a 0 to 1,000 line.", None, _nl(0, 1000, 100, [500])),
    ("In this problem we estimate where the arrow points.", None, _nl(0, 10000, 1000, [3000])),
    ("In this problem we decide left or right of the midpoint.", None, _nl(0, 10000, 1000, [3000, 9000])),
    ("In this problem we estimate on a 6,000 to 7,000 line.", None, _nl(6000, 7000, 100, [6250, 6800])),
    ("In this problem we draw arrows to about 3,450 and 3,900.", None, _nl(3000, 4000, 100, [3450, 3900])),
    ("In this problem we estimate A, B and C.", None, _nl(0, 10000, 1000, [1000, 7000, 9900])),
    ("In this problem we check Saad and Hamad.", None, _nl(0, 10000, 1000, [9000])),
    ("In this problem we find the end point from the midpoint.", None, _nl(0, 6000, 1000, [3000])),
])
upgrade_all(L, "exit", [
    ("In this problem we find the midpoint and draw an arrow to about 7,500.", SD, _nl(0, 10000, 2500, [5000, 7500], labels="all")),
    ("In this problem we estimate the arrow.", SE, _nl(0, 10000, 1000, [6000])),
])

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, NL, CLK, FB, MON, c  # noqa: E402


def est(a, b, step, marks, labels=None, ask="the arrow", extra=None):
    """support card: estimate on a number line from a to b."""
    mid = (a + b) // 2
    return S([f"Make a floor line with tape from {c(a)} to {c(b)}. Put a sticky note at the midpoint, {c(mid)}.", f"Mark the steps of {c(step)}.", f"Stand on {ask}. Is it before or after the midpoint? Which mark is it nearest?"],
             [f"Draw the line. Mark {c(a)}, {c(mid)} and {c(b)}.", f"Fold the gaps in half again to find more marks. Place {ask} between 2 marks."],
             "“Find the midpoint first. Then the nearest mark.”", [NL(a, b, step, labels=labels or [a, mid, b], marks=list(marks))], extra)


done(L, warm=[
    wmul(9, 3),
    W("In this box we read the time 9:45.", ["The hour hand is between 9 and 10: 9.", "The minute hand is on 9: count in 5s to 45.", "9:45, quarter to 10."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 9:45.",
      "Writing 10:45 or 9:09. Response: “The hour hand has not reached 10. The minute hand on 9 means 45.”", [CLK("9:45")],
      S(["Set a real clock to 9:45.", "Count the minute hand in 5s: 45."], ["Draw a clock. Shade 3 quarters from 12.", "45 minutes past 9: 9:45."], "“3 quarters past is 45 minutes.”", [CLK("9:45")])),
    W("In this box we find the fraction not shaded.", ["Count all the parts: 10.", "6 are shaded. 10 − 6 = 4 are not.", "4/10."],
      "The parts not shaded are a fraction of the whole too.", "Frame: “___ out of 10 parts are not shaded.”", "Fold a strip into 10. Shade 6.",
      "Writing 6/10. Response: “Count the white parts.”", [FB(10, 6)],
      S(["Fold a strip into 10 parts. Shade 6.", "Count the white parts: 4."], ["Draw the bar. Put a dot in each white part.", "4 dots out of 10 parts."], "“4 out of 10 parts are not shaded.”", [FB(10, 6)])),
    W("In this box we count QR 1, QR 1, 25 dh and 10 dh.", ["Count the notes: QR 2.", "Count the coins: 25, 35 dh.", "QR 2 and 35 dh."],
      "Count the notes, then the coins.", "Frame: “QR ___ and ___ dh.”", "Give play money: 2 QR 1 notes, 25 dh and 10 dh.",
      "Writing 37 (counting each piece as 1). Response: “Read the number on each note and coin.”", [MON([1, 1], [25, 10])],
      S(["Lay the notes, then the coins.", "Notes: QR 2. Coins: 25, 35 dh."], ["Draw the notes and coins.", "Write QR 2 and 35 dh."], "“Notes first, then coins.”", [MON([1, 1], [25, 10])])),
], sup={
    "prereq": [
        S(["Make a floor line from 0 to 1,000.", "Fold the tape in half: the midpoint is 500."], ["Draw the line. Split it into 2 equal parts.", "1,000 ÷ 2 = 500."], "“Half of 1,000 is 500.”", [NL(0, 1000, 100, labels=[0, 500, 1000], marks=[500])]),
        S(["Make a floor line from 0 to 10,000.", "Fold the tape in half: the midpoint is 5,000."], ["Draw the line. Split it into 2 equal parts.", "10,000 ÷ 2 = 5,000."], "“Half of 10,000 is 5,000.”", [NL(0, 10000, 1000, labels=[0, 5000, 10000], marks=[5000])]),
        S(["Make a line from 0 to 100. Fold it in half, then in half again.", "4 equal parts: each is 25."], ["Draw the line in 4 parts.", "1 quarter of 100 is 25."], "“1 quarter of 100 is 25.”", [NL(0, 100, 25, labels="all", marks=[25])]),
    ],
    "ido": [
        est(0, 100, 10, [50], ask="the midpoint", extra="100 ÷ 2 = 50."),
        est(0, 10000, 1000, [1500]),
        S(["Make a floor line 0 to 10,000. Count the marks: each interval is 2,000.", "The arrow is halfway between 6,000 and 8,000: 7,000."], ["Draw the line. Write each mark: 0, 2,000, 4,000 … 10,000.", "Talal counted the marks as 1,000s."],
          "“Find the size of each interval first.”", [NL(0, 10000, 2000, labels="all", marks=[7000])]),
    ],
    "wedo": [
        est(0, 10000, 2500, [4500], labels="all", ask="4,500"),
        est(0, 10000, 2500, [7300], labels="all", ask="7,300"),
        est(0, 10000, 1000, [1200, 2900, 9900], ask="each number"),
        S(["Make a floor line. The midpoint is 4,000.", "Walk from 0 to 4,000. Walk the same again: 8,000."], ["Draw the line. Mark 0 and 4,000 in the middle.", "4,000 + 4,000 = 8,000."], "“Double the midpoint to find the end.”",
          [NL(0, 8000, 1000, labels=[0, 4000, 8000], marks=[4000])]),
    ],
    "youdo": [
        est(0, 1000, 100, [500], ask="the midpoint", extra="1,000 ÷ 2 = 500."),
        est(0, 10000, 1000, [3000]),
        S(["Make a floor line 0 to 10,000. Stand on 5,000.", "3,000 is before 5,000: left. 9,000 is after 5,000: right."], ["Draw the line. Mark 5,000.", "Smaller numbers go left. Bigger go right."],
          "“Less than the midpoint: left.”", [NL(0, 10000, 1000, labels=[0, 5000, 10000], marks=[3000, 9000])]),
        est(6000, 7000, 100, [6250, 6800], ask="each arrow"),
        est(3000, 4000, 100, [3450, 3900], ask="3,450 and 3,900"),
        est(0, 10000, 1000, [1000, 7000, 9900], ask="A, B and C"),
        S(["Make a floor line 0 to 10,000. Stand where the arrow is: past 5,000, near 10,000.", "900 is near 0. 9,000 is near 10,000."], ["Draw the line. Mark 900 and 9,000.", "Which mark is at the arrow?"],
          "“Check: is it near 0 or near 10,000?”", [NL(0, 10000, 1000, labels=[0, 5000, 10000], marks=[900, 9000])]),
        S(["Make a floor line. The midpoint is 3,000.", "Walk 0 to 3,000. Walk the same again: 6,000."], ["Draw the line. Mark 0 and 3,000 in the middle.", "3,000 + 3,000 = 6,000."], "“Double the midpoint.”",
          [NL(0, 6000, 1000, labels=[0, 3000, 6000], marks=[3000])]),
    ],
    "exit": [
        est(0, 10000, 2500, [5000, 7500], labels="all", ask="7,500", extra="7,500 is halfway between 5,000 and 10,000."),
        est(0, 10000, 1000, [6000]),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Numbers to 10,000 are Grade 4 (4.NBT.A.2)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
