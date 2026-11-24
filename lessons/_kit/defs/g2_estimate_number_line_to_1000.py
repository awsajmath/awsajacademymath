"""G2 · Estimate on a number line to 1,000.
Sources: WRM Y3 Autumn Block 1 Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Number lines are redrawn big and clean for SPED/ELL, with the
halfway mark in red, write-in boxes and orange arrows (defs/_g2_numberline.py)."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g2_numberline import nl, frame, pick, write

HALF = lambda a, b: frame(f'Halfway between {a} and {b} is {BOX}')
CLOSER = frame(f'It is more / less than halfway. It is closer to {BOX}')
H = dict(W=400, fs=26, abw=62)          # half-width lines: bigger text

L = dict(
    id="G2_Estimate_on_a_number_line_to_1000", warm_h=30, check_h=48,
    tools=["numberline", "flat", "pv100", "pv10"],
    grade="Grade 2",
    title="Estimate on a number line to 1,000",
    ican="I can find halfway and estimate where numbers go on a number line to 1,000.",
    ccss="2.MD.B.6, 2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 11",
    warm_domains=["Money", "Shapes", "Multiply", "Mass"],
    warm=[
        dict(low=dict(q=f'<p class="big">4 nickels = {SBOX}¢</p>', a="20¢", slide="4 nickels = ___¢"),
             high=dict(q=f'<p class="big">$1 = {SBOX} quarters</p>', a="4", slide="$1 = ___ quarters")),
        dict(low=dict(q=f'A shape with 6 sides is a…{choices(["pentagon", "hexagon"])}', a="hexagon", slide="A shape with 6 sides is a pentagon or a hexagon?"),
             high=dict(q=f'A cone has {SBOX} flat face.', a="1", slide="A cone has ___ flat face.")),
        dict(low=dict(q=f'<p class="big">5 × 10 = {SBOX}</p>', a="50", slide="5 × 10 = ___"),
             high=dict(q=f'<p class="big">4 × 8 = {SBOX}</p>', a="32", slide="4 × 8 = ___")),
        dict(low=dict(q=f'Which is <b>lighter</b>?{choices(["2 kg", "200 g"])}', a="200 g", slide="Which is lighter: 2 kg or 200 g?"),
             high=dict(q=f'Order from <b>lightest</b>: 4 kg, 40 g, 400 g<p class="big">{SBOX}, {SBOX}, {SBOX}</p>', a="40 g, 400 g, 4 kg", slide="Order from lightest: 4 kg, 40 g, 400 g")),
    ],
    prereq=[
        dict(q=f'<p class="big">Half of 10 = {SBOX}</p>', a="5", slide="Half of 10 = ___"),
        dict(q=f'<p class="big">100 ÷ 2 = {SBOX}</p>', a="50", slide="100 ÷ 2 = ___"),
        dict(q=f'<p class="big">1,000 ÷ 2 = {SBOX}</p>', a="500", slide="1,000 ÷ 2 = ___"),
    ],
    intro=dict(
        vocab=[("estimate", "a close, sensible guess"), ("halfway", "the middle"), ("closer to", "nearer to")],
        svg=nl(0, 1000, 2, labels="all", red=[500], arrows=[(600, "600")]),
        rule="Find halfway first. Is the number more or less than halfway? Which end is it closer to? Then estimate.",
        stem="___ is more / less than halfway, so it is closer to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the missing numbers.", svg=nl(100, 200, 10, labels=[100, 110, 150, 200], arrows=[(120, None), (185, None)]),
             work=HALF(180, 190), a="120 · 185 (halfway between 180 and 190)",
             notes="SAY: 'Each interval is worth 10.' Jump 100, 110, 120: write 120. ASK: 'Is the next arrow on a mark?' (No.) 'It is between 180 and 190, right in the middle. Halfway between 180 and 190 is 185.'"),
        dict(wide=True, prompt="Write the missing numbers.", svg=nl(0, 1000, 10, labels=[0, 100, 200, 500, 800, 900, 1000], arrows=[(450, None), (850, None)]),
             work=HALF(400, 500) + HALF(800, 900), a="450 · 850",
             notes="SAY: 'Each interval is worth 100.' Point between 400 and 500. THINK ALOUD: 'Half of 100 is 50. 400 + 50 = 450.' Same for 850. ASK: 'Why can we not say 300?' (It is not on the mark.)"),
        dict(wide=True, prompt="Estimate where 30 belongs. Draw an arrow.", svg=nl(0, 50, 1, labels="ends", red=[25], draw=True, room=30),
             work=frame(f'Halfway between 0 and 50 is {BOX}') + frame(f'30 is {pick("more", "less")} than halfway.') + frame(f'30 is closer to {BOX} than to 0.'),
             a="Halfway is 25. 30 is more than halfway, so it is closer to 50. The arrow goes just right of 25.",
             notes="SAY: 'There are no marks, so find halfway first: half of 50 is 25.' Mark 25 in red. ASK: 'Is 30 more or less than 25?' (More.) 'So 30 goes a little after halfway, closer to 50.' Draw the arrow just right of 25."),
    ],
    wedo=[
        dict(wide=True, prompt="Estimate where 220, 289 and 251 go. Draw arrows.", svg=nl(200, 300, 4, labels="all", red=[250], draw=True, room=30),
             work=frame(f'289 is closer to {BOX} than to 275.'), a="220: just before 225 · 251: just after 250 · 289: past 275, close to 300",
             notes="Partners first read the marked numbers 225, 250, 275 (a quarter, halfway, three quarters). SAY: 'I mark numbers I know to make it easier.' For each number ASK: 'Which marked number is it closest to?'"),
        dict(wide=True, prompt="Write the number halfway along each line.",
             svg=write(svg.stack(nl(0, 10, 2, labels="ends", boxes=[5], W=340, fs=30), nl(0, 100, 2, labels="ends", boxes=[50], W=340, fs=30), nl(0, 1000, 2, labels="ends", boxes=[500], W=340, fs=30), gap=4)),
             work=frame("What do you notice?"), a="5 · 50 · 500. Same place on the line, but each number is ten times bigger.",
             notes="ASK: 'What is half of 10? Half of 100? Half of 1,000?' Partners fill the boxes. ASK: 'What do you notice?' (The middle is in the same place; 5, 50, 500 each ten times the last.)"),
        dict(prompt="Estimate the numbers the arrows are pointing to.", svg=nl(0, 1000, 10, labels=[0, 500, 1000], arrows=[(50, None), (350, None), (750, None)], **H),
             work="", a="about 50 · about 350 · about 750 (each is halfway between two hundreds)",
             notes="ASK: 'What is each interval worth?' (100.) For each arrow: 'Which two hundreds is it between? Is it halfway?' Accept close answers: 50, 350, 750."),
        dict(prompt="Halfway is 500. Left or right of halfway?", svg=nl(0, 1000, 2, labels="all", red=[500], **H),
             work=frame(f'300 is to the {pick("left", "right")}') + frame(f'800 is to the {pick("left", "right")}'), a="300 is to the left · 800 is to the right",
             notes="SAY: 'Left means less than halfway. Right means more than halfway.' ASK: 'Is 300 more or less than 500?' (Less, so left.) Partners circle and say: '800 is more than 500, so it is to the right.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number halfway.", svg=nl(600, 800, 2, labels="ends", boxes=[700], **H),
             work="", a="700"),
        dict(stars=1, prompt="Circle the closer number.", svg=nl(300, 400, 10, labels="ends", arrows=[(320, "")], **H),
             work=frame(f'The arrow is closer to {pick("300", "400")}'), a="300 (the arrow is at about 320)"),
        dict(stars=1, prompt="Halfway is 500. Left or right of halfway?", svg=nl(0, 1000, 2, labels="all", red=[500], **H),
             work=frame(f'99 is to the {pick("left", "right")}') + frame(f'501 is to the {pick("left", "right")}'), a="99: left · 501: right (just after halfway)"),
        dict(stars=2, prompt="Estimate the numbers the arrows are pointing to.", svg=nl(300, 400, 10, labels=[300, 350, 400], arrows=[(315, None), (355, None), (385, None)], **H),
             work="", a="about 315 · about 355 · about 385 (each interval is worth 10)"),
        dict(stars=2, prompt="Estimate where 200, 400 and 900 belong. Draw arrows.", svg=nl(0, 1000, 4, labels=[0, 500, 1000], draw=True, room=34, **H),
             work=frame(f'Each mark is worth {BOX}'), a="Marks are 250, 500, 750. 200: just before 250 · 400: between 250 and 500, closer to 500 · 900: between 750 and 1,000, closer to 1,000"),
        dict(stars=2, prompt="Estimate where 506, 545 and 599 belong. Draw arrows.", svg=nl(500, 600, 1, labels="ends", red=[550], red_labels=True, draw=True, room=34, **H),
             work="", a="506: very close to 500 · 545: just before 550 (halfway) · 599: right next to 600"),
        dict(stars=3, prompt="Tiny put 109 here. Is Tiny correct?", svg=nl(100, 200, 1, labels="ends", arrows=[(190, "109")], draw=True, **H),
             work=yes_no() + frame("Draw a better arrow."), a="No. 109 is only 9 more than 100, so it goes just after 100, not near 200."),
        dict(stars=3, prompt="Whitney put a number here. Draw an arrow for the same number on the other line.",
             svg=svg.stack(nl(0, 1000, 1, labels="ends", arrows=[(400, "")], W=400, fs=26), nl(0, 500, 1, labels="ends", draw=True, room=20, W=400, fs=26), gap=8),
             work=frame(f'Whitney’s number is about {BOX}'), a="About 400 (a little less than halfway to 1,000). On 0 to 500, 400 is near the end: 100 before 500."),
    ],
    exit=[
        dict(wide=True, prompt="Is 934 closer to 900 or 1,000?", svg=nl(900, 1000, 10, labels=[900, 950, 1000], red=[950], arrows=[(934, "934")], W=420, fs=24, abw=70),
             work=frame(f'934 is closer to {pick("900", "1,000")}'), a="900 (halfway is 950; 934 is less than halfway)"),
        dict(wide=True, prompt="Estimate where 250 belongs. Draw an arrow.", svg=nl(0, 1000, 2, labels="all", red=[500], draw=True, room=34, W=420, fs=24),
             work=frame(f'250 is {pick("more", "less")} than halfway.'), a="Halfway between 0 and 500 (a quarter of the way). Less than halfway. It is an estimate because 250 is between the marks."),
    ],
)

# ---------- Guide D (Y3 Aut B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 11 · Estimate on a number line to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1BgdOIiGTJE9uTseZXhaouZDlnrbjRn3K/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a number falls between marks we estimate its position: find halfway, then judge which end it is closer to: “___ is more / less than halfway, so it is closer to ___.”</p>
<div class="dnm"><b>Do not miss:</b> numbers between marks are estimated. Find the midpoint first, then decide which end is nearer.</div>
<h4>Key model</h4><p>A number line split at halfway (red mark), then into quarters for a closer estimate.</p>
<h4>Avoid</h4><p>Treating an estimate as one exact answer: partners may differ and both be sensible. Do not put every between-number at halfway.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: money, shapes, multiply, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Half of 10 = 5.</li><li>100 ÷ 2 = 50.</li><li>1,000 ÷ 2 = 500.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot find the midpoint of a range, estimating is not accessible. Secure “halfway between 0 and 1,000 is 500” before the Learn slide. Run the TA pre-teach (read exact values on a 0 to 1,000 line first).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>estimate</b> = a close, sensible guess</li><li><b>halfway</b> (midpoint) = the middle</li><li><b>closer to</b> = nearer to</li></ul>
<h4>Teacher words</h4><ul><li>“What number is halfway between ___ and ___?”</li><li>“Is ___ closer to ___ or ___? How do you know?”</li><li>“Is it more or less than halfway?”</li><li>“Why can you only estimate? How could you be more accurate?”</li></ul>
<h4>Routine</h4><p>Find halfway, ask closer to which end, more or less than halfway, place, explain. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the start and end; find the interval value.</li><li>Mark halfway.</li><li>Ask: closer to which mark?</li><li>Ask: more or less than halfway?</li><li>Place the arrow and explain.</li></ol>
<h4>Watch for</h4><ul><li><b>Values cannot fall between marks:</b> “Numbers live in the gaps too. Estimate where.”</li><li><b>Snaps to the nearest mark:</b> “Is it before or after that mark?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to halfway; partner B says “___ is more / less than halfway, so it is closer to ___”; swap.</p>
<h4>Watch for</h4><ul><li><b>Everything at the midpoint:</b> “More or less than halfway? Which end is nearer?”</li><li><b>“Closer” unclear (ELL):</b> point: “closer = nearer.” Chorus “closer to ___.”</li></ul>
<h4>If stuck</h4><p>Quarter the line and offer three choices, then ask them to justify.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Accept sensible estimates: two partners can differ and both be right.</p>
<h4>Skip if overloaded</h4><p>Protect: halfway, closer to, place and explain. Leave the ★★★ Tiny and Whitney problems until closer-to on 100s is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>934 is closer to 900 than 1,000. Shows: closer-to reasoning between marks.</li><li>250 goes a quarter of the way along 0 to 1,000. Shows: placing and justifying an estimate.</li></ul>
<h4>Show call</h4><p>Show Ron's arrow for 685 drawn just after 600 on a 0 to 1,000 line in 100s. “What mistake has Ron made? Show a better estimate.” (685 is past halfway between 600 and 700, so it is closer to 700.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Halfway between ___ and ___ is ___.” “___ is more / less than halfway, so it is closer to ___.”</p><h4>Support</h4><p>Keep a big 0 to 1,000 line with 500 in red, and 100 flats, on display.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have real coins, a cone shape and a 1 kg bag on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Halve a small number.", say="“Half of 10? Share 10 into 2 equal groups.”", ell="Frame: “Half of 10 is ___.”", tier2="Split 10 cubes into two equal towers.",
        watch="Answering 2 or 20. Response: “Half means 2 equal parts. How many in each?”"),
    _gd(point="Halve 100: the midpoint of 0 and 100.", say="“100 ÷ 2? 50 and 50 make 100.”", ell="Gesture: two hands making two equal halves.", tier2="Fold a 0 to 100 paper strip in half and read the middle.",
        watch="Answering 98 (subtracting 2). Response: “÷ 2 means split into 2 equal parts.”"),
    _gd(point="Halve 1,000: the midpoint of 0 and 1,000.", say="“If half of 10 is 5 and half of 100 is 50, half of 1,000 is…?”", ell="Choral: “5, 50, 500.”",
        tier2="Show 10 flats; split them into two piles of 5 flats.", watch="Answering 50. Response: “1,000 is ten 100s. Half is five 100s.”",
        stuck="Gate: if halving is not secure, estimating is not accessible. Secure halfway of 0 and 1,000 first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Find halfway first; then decide which end the number is closer to.", ell="Pre-teach 3 words only: estimate, halfway, closer to. Point to the red middle mark as you say “halfway”.",
                       student="“___ is more / less than halfway, so it is closer to ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: mark 500 in red on a big line, then 250 and 750. Keep it visible while students estimate.")
for p, g in zip(L["ido"], [
    _gd(point="Read exact values, then a halfway point: 185 is halfway between 180 and 190.", steps="1. Find the interval value. 2. Count to the marks. 3. For a between-point, halve the interval.",
        say="“Each interval is worth 10. Halfway between 180 and 190 is 185.”", student="“Halfway between 180 and 190 is 185.”", ell="Point and chorus “between” and “halfway”.",
        tier2="Zoom in: draw 180 to 190 with 10 small marks.", watch="Writing 190 (snapping to the mark). Response: “Is it on the mark? No. It is halfway.”"),
    _gd(point="Halfway between hundreds: half of 100 is 50, so 450 and 850.", say="“Half of 100 is 50. 400 + 50 = 450.”", student="“Halfway between 800 and 900 is 850.”",
        ell="Frame: “Halfway between ___ and ___ is ___.”", tier2="Use 100 flats: half a flat is 50.", watch="Writing 500 or 405. Response: “Half of one interval. The interval is 100, so half is 50.”"),
    _gd(point="No marks: find halfway (25), then more or less than halfway.", steps="1. Halve the line. 2. More or less than halfway? 3. Closer to which end? 4. Draw.",
        say="“30 is more than 25, so it goes just after halfway, closer to 50.”", student="“30 is more than halfway, so it is closer to 50.”",
        ell="Pair “closer to” with “nearer to” and point to each end.", tier2="Forced choice: “Is 30 before or after the red mark?”",
        watch="Arrow right at 50 or at 25. Response: “30 is only a little more than 25.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Use known marks (225, 250, 275) to place numbers more accurately.", say="“Which marked number is it closest to?”", student="“289 is closer to 300 than to 275.”",
        ell="Partners say the stem together, then one alone.", tier2="Write 225, 250, 275 under the marks first.",
        watch="Putting 251 at 275. Response: “251 is just 1 more than 250.”"),
    _gd(point="Halfway is the same place on every line: 5, 50, 500.", say="“Half of 10? Half of 100? Half of 1,000? What do you notice?”", student="“The middle is 5, then 50, then 500.”",
        ell="Frame: “I notice ___.”", tier2="Fold three paper strips in half.", watch="Writing 50 on the 0 to 10 line. Response: “Read the end: half of 10.”"),
    _gd(point="Estimate arrows between hundreds.", say="“Which two hundreds is it between? Is it halfway?”", student="“It is halfway between 300 and 400. It is about 350.”",
        ell="Frame: “It is between ___ and ___.”", tier2="Label the hundreds lightly first.", watch="Writing 3 or 400 (snapping). Response: “On a mark or between marks?”"),
    _gd(point="Left of halfway = less than 500; right = more than 500.", say="“Is 300 more or less than 500?”", student="“800 is more than 500, so it is to the right.”",
        ell="Gesture left and right; teach “left = less”.", tier2="Forced choice with the red mark covered and uncovered.",
        watch="Mixing up left and right. Response: “Numbers get bigger to the right.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Halfway between 600 and 800 is 700.", steps="1. Read both ends. 2. The difference is 200. 3. Half is 100. 4. 600 + 100.",
        tell="“The line starts at 600, not 0.”", ell="Frame: “Halfway between 600 and 800 is ___.”", tier2="Count in 100s: 600, 700, 800. The middle one is halfway.",
        watch="Writing 400 (half of 800). Response: “Start at 600. Go halfway to 800.”"),
    _gd(point="Closer to 300 or 400?", steps="1. Find halfway (350). 2. Is the arrow before or after it? 3. Circle the closer end.",
        tell="“Look at the middle mark. Which side is the arrow?”", ell="Frame: “The arrow is closer to ___.”", tier2="Put a finger on each end; which finger is nearer?",
        watch="Circling 400 because it is bigger. Response: “Which end is nearer, not bigger?”"),
    _gd(point="Left or right of halfway (500).", steps="1. Compare with 500. 2. Less = left, more = right.",
        tell="“Look out: 501 is just 1 more than 500.”", ell="Frame: “___ is to the left / right of halfway.”", tier2="Forced choice: “Is 99 more or less than 500?”",
        watch="Saying 99 is right (it has two 9s). Response: “Compare the hundreds: 99 has 0 hundreds.”"),
    _gd(point="★★ Estimate arrows on a 300 to 400 line in 10s.", steps="1. Each interval is worth 10. 2. Find the marks each side. 3. Halfway? Write about ___.",
        tell="“Each jump is 10, not 100.”", ell="Frame: “It is about ___.”", tier2="Write 310, 320 … lightly under the marks.",
        watch="Writing 3, 5, 8 or 500. Response: “Start at 300. Count in 10s.”"),
    _gd(point="★★ Quarters: 4 parts of 1,000 are 250 each.", steps="1. 1,000 ÷ 4 = 250. 2. Label 250, 500, 750. 3. Place each number near its closest mark.",
        tell="“Label the marks first: 250, 500, 750.”", ell="Frame: “200 is just before 250.”", tier2="Give the marks labelled.",
        watch="Thinking the marks are 100, 200, 300. Response: “4 parts for 1,000. 1,000 ÷ 4.”"),
    _gd(point="★★ No marks inside: use halfway (550) to estimate.", steps="1. Find halfway: 550. 2. More or less than halfway? 3. How close to an end?",
        tell="“506 is very close to 500. 599 is very close to 600.”", ell="Frame: “___ is close to ___.”", tier2="Forced choice: “Near 500, near 550, or near 600?”",
        watch="Putting 506 near 600 (reading the 6). Response: “506 is only 6 more than 500.”"),
    _gd(point="★★★ Tiny's 109 is far too near 200.", steps="1. Find halfway (150). 2. 109 is less than halfway. 3. 109 is only 9 past 100.",
        tell="“Look at the ones: 109 is just after 100.”", ell="Frame: “Tiny is wrong because ___.”", tier2="Zoom: 100 to 110 on a ones line.",
        watch="Agreeing because 9 is big. Response: “109 is 100 and 9 more. Just after 100.”", reveals="Place value inside estimating. Skip if overloaded."),
    _gd(point="★★★ The same number on a different line: 400 is less than halfway on 0 to 1,000 but near the end of 0 to 500.", steps="1. Estimate Whitney's number (about 400). 2. Find halfway on 0 to 500 (250). 3. 400 is past halfway, close to 500. Draw.",
        tell="“The number stays the same. Its place on the line changes.”", ell="Frame: “Whitney's number is about ___.”", tier2="Give the halfway mark on each line in red.",
        watch="Drawing the arrow in the same place on both lines. Response: “The end is 500 now. Where is 400?”", reveals="Position depends on the scale. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Closer-to reasoning between marks: 934 is closer to 900.", ell="Frame: “934 is closer to ___.”", tier2="Forced choice with 950 marked.",
        watch="Circling 1,000 because 934 is big. Response: “Halfway is 950. Is 934 more or less?”", reveals="Closer-to reasoning between marks."),
    _gd(point="Place 250 and justify it as an estimate.", ell="Frame: “250 is less than halfway.”", tier2="Allow halving the left half first.",
        watch="Arrow on 500. Response: “250 is half of 500, not 500.”", reveals="Placing and justifying an estimate. Students who place it at 500 need the TA worksheet tomorrow."),
]): p["guide"] = g
