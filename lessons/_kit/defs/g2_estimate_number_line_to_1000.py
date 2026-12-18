"""G2 · Estimate on a number line to 1,000.
Sources: WRM Y3 Autumn Block 1 Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Number lines are redrawn big and clean for SPED/ELL, with the
halfway mark in red, write-in boxes and orange arrows (defs/_g2_numberline.py).
Upgraded 24 Nov (yb11): spaced 4-box warm-up, student lines, full notes, dirhams, answers written under the lines."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd, coins_svg
from defs._g2_numberline import nl, frame, pick, write
from defs._yb03 import flats as _flats

H = dict(W=400, fs=26, abw=62)          # half-width lines: bigger text

L = dict(
    id="G2_Estimate_on_a_number_line_to_1000", warm_h=30, check_h=48,
    tools=["numberline", "flat", "pv100", "pv10"],
    grade="Grade 2",
    title="Estimate on a number line to 1,000",
    ican="I can find halfway and estimate where numbers go on a number line to 1,000.",
    ccss="2.MD.B.6, 2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 11",
    warm_domains=["Subtract", "Money", "Arrays", "Count in 50s"],
    warm=[
        dict(low=dict(q='<p class="big">15 − 6 =</p>', a="9", slide="15 − 6 = ___"),
             high=dict(q='<p class="big">15 − 6 =</p>', a="9", slide="15 − 6 = ___")),
        dict(low=dict(q='Circle the group with more money.', a="the two 25 dh coins (50 dirhams)", slide="Circle the group with more money."),
             high=dict(q='Circle the group with more money.', a="the two 25 dh coins (50 dirhams)", slide="Circle the group with more money.")),
        dict(low=dict(q='Count the dots.', a="12", slide="Count the dots."),
             high=dict(q='Count the dots.', a="12", slide="Count the dots.")),
        dict(low=dict(q='IX = ___', a="9", slide="IX = ___"),
             high=dict(q='IX = ___', a="9", slide="IX = ___")),
    ],
    prereq=[
        dict(q=f'Half of 10 = {SBOX}', a="5", slide="Half of 10 = ___"),
        dict(q='<p class="big">100 ÷ 2 =</p>', a="50", slide="100 ÷ 2 = ___", calc=True),
        dict(q='<p class="big">1,000 ÷ 2 =</p>', a="500", slide="1,000 ÷ 2 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("estimate", "a close, sensible guess"), ("halfway", "the middle"), ("closer to", "nearer to")],
        svg=nl(0, 1000, 2, labels="all", red=[500], arrows=[(600, "600")]),
        rule="Find halfway first. Is the number more or less than halfway? Which end is it closer to? Then estimate.",
        stem="___ is more / less than halfway, so it is closer to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the missing numbers.",   # picture option (decision 8): a hundred flat under each interval
             svg=svg.stack(nl(0, 1000, 10, labels=[0, 100, 200, 500, 800, 900, 1000], arrows=[(450, None), (850, None)]), _flats(10, s=5, per_row=10, gap=21), gap=6).replace("<svg ", '<svg data-write="1" ', 1),
             work="", a="450 · 850 (halfway between 400 and 500, and between 800 and 900)",
             notes="SAY: 'Each interval is worth 100.' Point between 400 and 500. THINK ALOUD: 'Half of 100 is 50. 400 + 50 = 450.' Same for 850. ASK: 'Why can we not say 400?' (It is not on the mark.)"),
        dict(wide=True, prompt="Estimate where 30 belongs. Draw an arrow.", svg=nl(0, 50, 1, labels="ends", red=[25], red_labels=True, draw=True, room=30),
             work=frame(f'30 is {pick("more", "less")} than halfway. It is closer to {BOX}'),
             a="Halfway is 25. 30 is more than halfway, so it is closer to 50. The arrow goes just right of 25.",
             notes="SAY: 'There are no marks, so find halfway first: half of 50 is 25.' Point to 25 in red. ASK: 'Is 30 more or less than 25?' (More.) 'So 30 goes a little after halfway, closer to 50.' Draw the arrow just right of 25."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the missing numbers.", svg=nl(100, 200, 10, labels=[100, 110, 150, 200], arrows=[(120, None), (185, None)]),
             work="", a="120 · 185 (halfway between 180 and 190)",
             notes="ASK: 'What is each interval worth?' (10.) Count 100, 110, 120: write 120. ASK: 'Is the next arrow on a mark?' (No.) 'It is between 180 and 190, in the middle. Halfway between 180 and 190 is 185.'"),
        dict(wide=True, prompt="Estimate where 220, 289 and 251 go. Draw arrows.", svg=nl(200, 300, 4, labels="all", red=[250], draw=True, room=30),
             work=frame(f'289 is closer to {BOX} than to 275.'), a="220: just before 225 · 251: just after 250 · 289: past 275, close to 300",
             notes="Partners first read the marked numbers 225, 250, 275. SAY: 'I use numbers I know to make it easier.' For each number ASK: 'Which marked number is it closest to?'"),
        dict(prompt="Estimate the numbers the arrows point to.", svg=nl(0, 1000, 10, labels=[0, 500, 1000], arrows=[(50, None), (350, None), (750, None)], **H),
             work="", a="about 50 · about 350 · about 750 (each is halfway between two hundreds)",
             notes="ASK: 'What is each interval worth?' (100.) For each arrow: 'Which two hundreds is it between? Is it halfway?' Accept close answers: 50, 350, 750."),
        dict(prompt="Halfway is 500. Circle left or right.", svg=nl(0, 1000, 2, labels="all", red=[500], **H),
             work=frame(f'300 is to the {pick("left", "right")}') + frame(f'800 is to the {pick("left", "right")}'), a="300 is to the left · 800 is to the right",
             notes="SAY: 'Left means less than halfway. Right means more than halfway.' ASK: 'Is 300 more or less than 500?' (Less, so left.) Partners circle and say: '800 is more than 500, so it is to the right.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find halfway between 600 and 800.", svg=nl(600, 800, 2, labels="ends", red=[700], **H),
             work=frame(f'Halfway is {BOX}'), a="700"),
        dict(stars=1, prompt="Circle the closer number.", svg=nl(300, 400, 10, labels="ends", arrows=[(320, "")], **H),
             work=frame(f'The arrow is closer to {pick("300", "400")}'), a="300 (the arrow is at 320)"),
        dict(stars=1, prompt="Halfway is 500. Circle left or right.", svg=nl(0, 1000, 2, labels="all", red=[500], **H),
             work=frame(f'99 is to the {pick("left", "right")}') + frame(f'501 is to the {pick("left", "right")}'), a="99: left · 501: right (just after halfway)"),
        dict(stars=2, prompt="Estimate the numbers the arrows point to.", svg=nl(300, 400, 10, labels=[300, 350, 400], arrows=[(315, None), (355, None), (385, None)], **H),
             work="", a="about 315 · about 355 · about 385 (each interval is worth 10)"),
        dict(stars=2, wide=True, prompt="Estimate where 200, 400 and 900 belong. Draw arrows.", svg=nl(0, 1000, 4, labels=[0, 500, 1000], draw=True, room=40, fs=26),
             work=frame(f'Each mark is worth {BOX}'), a="250. Marks are 250, 500, 750. 200: just before 250 · 400: between 250 and 500, closer to 500 · 900: between 750 and 1,000, closer to 1,000"),
        dict(stars=2, wide=True, prompt="Estimate where 506, 545 and 599 belong. Draw arrows.", svg=nl(500, 600, 1, labels="ends", red=[550], red_labels=True, draw=True, room=40, fs=26),
             work="", a="506: very close to 500 · 545: just before 550 (halfway) · 599: right next to 600"),
        dict(stars=3, prompt="Dawood puts 109 here. Is Dawood right? Circle Yes or No.", svg=nl(100, 200, 1, labels="ends", arrows=[(190, "109")], draw=True, **H),
             work=yes_no() + frame("Draw a better arrow."), a="No. 109 is only 9 more than 100, so it goes just after 100, not near 200."),
        dict(stars=3, wide=True, prompt="Huda puts a number here. Draw an arrow for the same number on the other line.",
             svg=svg.stack(nl(0, 1000, 1, labels="ends", arrows=[(400, "")], fs=26), nl(0, 500, 1, labels="ends", draw=True, room=34, fs=26), gap=8),
             work=frame(f'Huda’s number is about {BOX}'), a="About 400 (a little less than halfway to 1,000). On 0 to 500, 400 is near the end: 100 before 500."),
    ],
    exit=[
        dict(prompt="Is 934 closer to 900 or 1,000?", svg=nl(900, 1000, 10, labels=[900, 950, 1000], red=[950], arrows=[(934, "934")], **H),
             work=frame(f'934 is closer to {pick("900", "1,000")}'), a="900 (halfway is 950; 934 is less than halfway)"),
        dict(prompt="Estimate where 250 belongs. Draw an arrow.", svg=nl(0, 1000, 2, labels="all", red=[500], draw=True, room=34, **H),
             work=frame(f'250 is {pick("more", "less")} than halfway.'), a="Less than halfway: halfway between 0 and 500 (a quarter of the way). It is an estimate because 250 is between the marks."),
    ],
)

# ---------- Guide D (Y3 Aut B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 11 · Estimate on a number line to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1BgdOIiGTJE9uTseZXhaouZDlnrbjRn3K/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a number falls between marks we estimate its position: find halfway, then judge which end it is closer to: “___ is more / less than halfway, so it is closer to ___.”</p>
<div class="dnm"><b>Do not miss:</b> numbers between marks are estimated. Find the midpoint first, then decide which end is nearer. Halfway is 5, 50, 500 on lines to 10, 100, 1,000 because half of each end is in the same place.</div>
<h4>Key model</h4><p>A number line split at halfway (red mark), then into quarters for a closer estimate.</p>
<h4>Avoid</h4><p>Treating an estimate as one exact answer: partners may differ and both be sensible. Do not put every between-number at halfway.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract (fluency), money (last term), arrays (last month), count in 50s (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Half of 10 = 5.</li><li>100 ÷ 2 = 50.</li><li>1,000 ÷ 2 = 500.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot find the midpoint of a range, estimating is not accessible. Secure “halfway between 0 and 1,000 is 500” before the Learn slide. Run the instructional assistant pre-teach (read exact values on a 0 to 1,000 line first). Ask: “What do you notice? 5, 50, 500.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>estimate</b> = a close, sensible guess</li><li><b>halfway</b> (midpoint) = the middle</li><li><b>closer to</b> = nearer to</li></ul>
<h4>Teacher words</h4><ul><li>“What number is halfway between ___ and ___?”</li><li>“Is ___ closer to ___ or ___? How do you know?”</li><li>“Is it more or less than halfway?”</li><li>“Why can you only estimate? How could you be more accurate?”</li></ul>
<h4>Routine</h4><p>Find halfway, ask closer to which end, more or less than halfway, place, explain. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the start and end; find the interval value.</li><li>Mark halfway.</li><li>Ask: closer to which mark?</li><li>Ask: more or less than halfway?</li><li>Place the arrow and explain.</li></ol>
<h4>Watch for</h4><ul><li><b>Values cannot fall between marks:</b> “Numbers live in the gaps too. Estimate where.”</li><li><b>Snaps to the nearest mark:</b> “Is it before or after that mark?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to halfway; partner B says “___ is more / less than halfway, so it is closer to ___”; swap.</p>
<h4>Watch for</h4><ul><li><b>Everything at the midpoint:</b> “More or less than halfway? Which end is nearer?”</li><li><b>“Closer” unclear (ELL):</b> point: “closer = nearer.” Chorus “closer to ___.”</li></ul>
<h4>If stuck</h4><p>Quarter the line and offer three choices, then ask them to explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Accept sensible estimates: two partners can differ and both be right.</p>
<h4>Skip if overloaded</h4><p>Protect: halfway, closer to, place and explain. Leave the ★★★ Dawood and Huda problems until closer-to on 100s is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>934 is closer to 900 than 1,000. Shows: closer-to reasoning between marks.</li><li>250 goes a quarter of the way along 0 to 1,000. Shows: placing and explaining an estimate.</li></ul>
<h4>Show call</h4><p>Show Rami's arrow for 685 drawn just after 600 on a 0 to 1,000 line in 100s. “What mistake has Rami made? Show a better estimate.” (685 is past halfway between 600 and 700, so it is closer to 700.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Halfway between ___ and ___ is ___.” “___ is more / less than halfway, so it is closer to ___.”</p><h4>Support</h4><p>Keep a big 0 to 1,000 line with 500 in red, and 100 flats, on display.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “This group has ___ dirhams.” “IX is ___.”",
    tier2="Read every box aloud. Have play dirham coins (1, 5, 10, 25, 50 dh), counters and a 0 to 1,000 number line on the table.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find half of 10.",
        steps=["Take 10 cubes.", "Share them into 2 equal groups.", "Count one group: 5."],
        tools=[{"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5]}],
        point="Half means 2 equal parts: 5 and 5 make 10.", say="“Half of 10? Share 10 into 2 equal groups.”", ell="Frame: “Half of 10 is ___.”", tier2="Split 10 cubes into two equal towers.",
        watch="Answering 2 or 20. Response: “Half means 2 equal parts. How many in each?”"),
    _gd(intro="In this problem we find half of 100.",
        steps=["Think: half of 10 is 5.", "100 is 10 tens. Half is 5 tens.", "Write 50."],
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [{"at": 50, "show": "?"}], "answer": 50}],
        point="Halve 100: the midpoint of 0 and 100 is 50, because 50 and 50 make 100.", say="“100 ÷ 2? 50 and 50 make 100.”", ell="Gesture: two hands making two equal halves.", tier2="Fold a 0 to 100 paper strip in half and read the middle.",
        watch="Answering 98 (subtracting 2). Response: “÷ 2 means split into 2 equal parts.”"),
    _gd(intro="In this problem we find half of 1,000.",
        steps=["Think: 1,000 is 10 hundreds.", "Half is 5 hundreds.", "Write 500."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "marks": [{"at": 500, "show": "?"}], "answer": 500}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}],
        point="Halve 1,000: the midpoint of 0 and 1,000 is 500, because 5 hundreds and 5 hundreds make 10 hundreds.", say="“If half of 10 is 5 and half of 100 is 50, half of 1,000 is…?”", ell="Choral: “5, 50, 500.”",
        tier2="Show 10 flats; split them into two piles of 5 flats.", watch="Answering 50. Response: “1,000 is ten 100s. Half is five 100s.”",
        stuck="Gate: if halving is not secure, estimating is not accessible. Secure halfway of 0 and 1,000 first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: estimate, halfway, closer to.",
                       point="Find halfway first; then decide which end the number is closer to. Halfway splits the line into 2 equal parts, so it tells us which end is nearer.",
                       ell="Pre-teach 3 words only: estimate, halfway, closer to. Point to the red middle mark as you say “halfway”.",
                       student="“___ is more / less than halfway, so it is closer to ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: mark 500 in red on a big line, then 250 and 750. Keep it visible while students estimate.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the numbers halfway between two hundreds.",
        steps=["Each interval is worth 100.", "The first arrow is between 400 and 500.", "Half of 100 is 50: 400 + 50 = 450.", "Do the same for 850."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 100, 200, 500, 800, 900, 1000], "marks": [{"at": 450, "show": "?"}, {"at": 850, "show": "?"}], "answers": [450, 850]}, {"k": "flat"}],
        point="Halfway between hundreds: half of 100 is 50, so 450 and 850.", say="“Half of 100 is 50. 400 + 50 = 450.”", student="“Halfway between 800 and 900 is 850.”",
        ell="Frame: “Halfway between ___ and ___ is ___.”", tier2="Use 100 flats: half a flat is 50.", watch="Writing 500 or 405. Response: “Half of one interval. The interval is 100, so half is 50.”"),
    _gd(intro="In this problem we estimate where 30 goes on a line from 0 to 50.",
        steps=["Halve the line: 25.", "30 is more than 25.", "So 30 is closer to 50.", "Draw the arrow just after 25."],
        tools=[{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 25, 50], "marks": [25, {"at": 30, "show": "?"}], "answer": 30}],
        point="No marks: find halfway (25), then more or less than halfway. 30 is only 5 past 25, so the arrow is just after the middle.",
        say="“30 is more than 25, so it goes just after halfway, closer to 50.”", student="“30 is more than halfway, so it is closer to 50.”",
        ell="Pair “closer to” with “nearer to” and point to each end.", tier2="Forced choice: “Is 30 before or after the red mark?”",
        watch="Arrow right at 50 or at 25. Response: “30 is only a little more than 25.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read a line from 100 to 200 that counts in 10s.",
        steps=["Each interval is worth 10.", "Count 100, 110, 120. Write 120.", "The next arrow is between 180 and 190.", "Halfway is 185."],
        tools=[{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 110, 150, 200], "marks": [{"at": 120, "show": "?"}, {"at": 185, "show": "?"}], "answers": [120, 185]}],
        point="Read exact values, then a halfway point: 185 is halfway between 180 and 190, because half of 10 is 5.",
        say="“Each interval is worth 10. Halfway between 180 and 190 is 185.”", student="“Halfway between 180 and 190 is 185.”", ell="Point and chorus “between” and “halfway”.",
        tier2="Zoom in: draw 180 to 190 with 10 small marks.", watch="Writing 190 (snapping to the mark). Response: “Is it on the mark? No. It is halfway.”"),
    _gd(intro="In this problem we place 220, 289 and 251 on a line from 200 to 300.",
        steps=["Read the marks: 225, 250, 275.", "220 is just before 225.", "251 is just after 250.", "289 is past 275, close to 300."],
        tools=[{"k": "numberline", "from": 200, "to": 300, "step": 25, "labels": "all", "marks": [250]}],
        point="Use known marks (225, 250, 275) to place numbers more accurately.", say="“Which marked number is it closest to?”", student="“289 is closer to 300 than to 275.”",
        ell="Partners say the stem together, then one alone.", tier2="Write 225, 250, 275 under the marks first.",
        watch="Putting 251 at 275. Response: “251 is just 1 more than 250.”"),
    _gd(intro="In this problem we estimate 3 arrows on a line from 0 to 1,000.",
        steps=["Each interval is worth 100.", "Find the two hundreds each arrow is between.", "Each arrow is halfway: about 50, 350, 750."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [{"at": 50, "show": "?"}, {"at": 350, "show": "?"}, {"at": 750, "show": "?"}], "answers": [50, 350, 750]}],
        point="Estimate arrows between hundreds: halfway between two hundreds ends in 50.", say="“Which two hundreds is it between? Is it halfway?”", student="“It is halfway between 300 and 400. It is about 350.”",
        ell="Frame: “It is between ___ and ___.”", tier2="Label the hundreds lightly first.", watch="Writing 3 or 400 (snapping). Response: “On a mark or between marks?”"),
    _gd(intro="In this problem we say if 300 and 800 are left or right of halfway.",
        steps=["Halfway is 500.", "300 is less than 500: left.", "800 is more than 500: right."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [300, 500, 800]}],
        point="Left of halfway = less than 500; right = more than 500, because numbers get bigger to the right.", say="“Is 300 more or less than 500?”", student="“800 is more than 500, so it is to the right.”",
        ell="Gesture left and right; teach “left = less”.", tier2="Forced choice with the red mark covered and uncovered.",
        watch="Mixing up left and right. Response: “Numbers get bigger to the right.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find halfway between 600 and 800.",
        steps=["Read both ends: 600 and 800.", "The difference is 200.", "Half of 200 is 100.", "600 + 100 = 700."],
        tools=[{"k": "numberline", "from": 600, "to": 800, "step": 100, "labels": "ends", "marks": [{"at": 700, "show": "?"}], "answer": 700}],
        point="Halfway between 600 and 800 is 700: it is the same distance from both ends.",
        tell="“The line starts at 600, not 0.”", ell="Frame: “Halfway between 600 and 800 is ___.”", tier2="Count in 100s: 600, 700, 800. The middle one is halfway.",
        watch="Writing 400 (half of 800). Response: “Start at 600. Go halfway to 800.”"),
    _gd(intro="In this problem we circle the end the arrow is closer to.",
        steps=["Find halfway: 350.", "Is the arrow before or after it? Before.", "Circle 300."],
        tools=[{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [320]}],
        point="Closer to 300 or 400? The arrow is before halfway, so it is nearer 300.",
        tell="“Look at the middle. Which side is the arrow?”", ell="Frame: “The arrow is closer to ___.”", tier2="Put a finger on each end; which finger is nearer?",
        watch="Circling 400 because it is bigger. Response: “Which end is nearer, not bigger?”"),
    _gd(intro="In this problem we say if 99 and 501 are left or right of 500.",
        steps=["Compare 99 with 500: less, so left.", "Compare 501 with 500: more, so right."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [99, 500, 501]}],
        point="Left or right of halfway (500): compare the hundreds first.",
        tell="“Look out: 501 is just 1 more than 500.”", ell="Frame: “___ is to the left / right of halfway.”", tier2="Forced choice: “Is 99 more or less than 500?”",
        watch="Saying 99 is right (it has two 9s). Response: “Compare the hundreds: 99 has 0 hundreds.”"),
    _gd(intro="In this problem we estimate 3 arrows on a line from 300 to 400.",
        steps=["Each interval is worth 10.", "Find the marks each side of the arrow.", "Halfway between them? Write about ___."],
        tools=[{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [{"at": 315, "show": "?"}, {"at": 355, "show": "?"}, {"at": 385, "show": "?"}], "answers": [315, 355, 385]}],
        point="★★ Estimate arrows on a 300 to 400 line in 10s: halfway between two tens ends in 5.",
        tell="“Each jump is 10, not 100.”", ell="Frame: “It is about ___.”", tier2="Write 310, 320 … lightly under the marks.",
        watch="Writing 3, 5, 8 or 500. Response: “Start at 300. Count in 10s.”"),
    _gd(intro="In this problem we place 200, 400 and 900 on a line cut into 4 equal parts.",
        steps=["1,000 ÷ 4 = 250.", "Label 250, 500, 750.", "Place each number near its closest mark."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": [0, 500, 1000], "marks": [{"at": 250, "show": "?"}, {"at": 750, "show": "?"}], "answers": [250, 750]}],
        point="★★ Quarters: 4 equal parts of 1,000 are 250 each, so the marks help us estimate.",
        tell="“Label the marks first: 250, 500, 750.”", ell="Frame: “200 is just before 250.”", tier2="Give the marks labeled.",
        watch="Thinking the marks are 100, 200, 300. Response: “4 parts for 1,000. 1,000 ÷ 4.”"),
    _gd(intro="In this problem we place 506, 545 and 599 on a line from 500 to 600.",
        steps=["Find halfway: 550.", "More or less than halfway?", "How close to an end? Draw each arrow."],
        tools=[{"k": "numberline", "from": 500, "to": 600, "step": 50, "labels": "all", "marks": [550]}],
        point="★★ No marks inside: use halfway (550) to estimate. 506 is only 6 past 500.",
        tell="“506 is very close to 500. 599 is very close to 600.”", ell="Frame: “___ is close to ___.”", tier2="Forced choice: “Near 500, near 550, or near 600?”",
        watch="Putting 506 near 600 (reading the 6). Response: “506 is only 6 more than 500.”"),
    _gd(intro="In this problem we check where Dawood puts 109.",
        steps=["Find halfway: 150.", "109 is less than halfway.", "109 is only 9 past 100.", "Circle No. Draw the arrow just after 100."],
        tools=[{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [{"at": 109, "show": "?"}], "answer": 109}],
        point="★★★ Dawood's 109 is far too near 200: 109 is 100 and 9 more.",
        tell="“Look at the ones: 109 is just after 100.”", ell="Frame: “Dawood is wrong because ___.”", tier2="Zoom: 100 to 110 on a ones line.",
        watch="Agreeing because 9 is big. Response: “109 is 100 and 9 more. Just after 100.”", reveals="Place value inside estimating. Skip if overloaded."),
    _gd(intro="In this problem we show the same number on two different lines.",
        steps=["Estimate Huda’s number: about 400.", "Find halfway on 0 to 500: 250.", "400 is past halfway, close to 500.", "Draw the arrow."],
        tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [400]}, {"k": "numberline", "from": 0, "to": 500, "step": 250, "labels": "all", "marks": [{"at": 400, "show": "?"}], "answer": 400}],
        point="★★★ The same number on a different line: 400 is less than halfway on 0 to 1,000 but near the end of 0 to 500.",
        tell="“The number stays the same. Its place on the line changes.”", ell="Frame: “Huda’s number is about ___.”", tier2="Give the halfway mark on each line in red.",
        watch="Drawing the arrow in the same place on both lines. Response: “The end is 500 now. Where is 400?”", reveals="Position depends on the scale. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we say if 934 is closer to 900 or 1,000.",
        steps=["Find halfway: 950.", "934 is less than 950.", "Circle 900."],
        point="Closer-to reasoning between marks: 934 is closer to 900.", ell="Frame: “934 is closer to ___.”", tier2="Forced choice with 950 marked.",
        watch="Circling 1,000 because 934 is big. Response: “Halfway is 950. Is 934 more or less?”", reveals="Closer-to reasoning between marks."),
    _gd(intro="In this problem we estimate where 250 goes on a line from 0 to 1,000.",
        steps=["Halfway is 500.", "250 is less: left of 500.", "250 is half of 500: draw the arrow halfway between 0 and 500."],
        point="Place 250 and explain it as an estimate.", ell="Frame: “250 is less than halfway.”", tier2="Allow halving the left half first.",
        watch="Arrow on 500. Response: “250 is half of 500, not 500.”", reveals="Placing and explaining an estimate. Students who place it at 500 need the instructional assistant worksheet tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">15 − 6 =</p>', a="9", slide="15 − 6 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Circle the group with more money.<div class="vis">{coins_svg([[25, 25], [10, 10, 10, 10]], sep=50, grade="Grade 2")}</div>', a="the two 25 dh coins (50 dirhams, not 40)",
         slide="Circle the group with more money: 25 dh + 25 dh, or 10 dh + 10 dh + 10 dh + 10 dh?", strand="Money", when="last term", calc=False),
    dict(q=f'Count the dots. 3 rows of 4.<div class="vis">{svg.dot_array(3, 4, r=12, gap=34)}</div><p class="frame">{BOX} dots</p>', a="12 (3 × 4 = 12)",
         slide="3 rows of 4. How many dots?", strand="Arrays", when="last month", calc=False),
    dict(q=f'Count in 50s. Write the next number.<p class="big">150, 200, 250, {BOX}</p>', a="300", slide="Count in 50s: 150, 200, 250, ___", strand="Count in 50s", when="last week", calc=False),   # off-grade audit 27 Nov: was a Roman numeral (not in the CCSS)
]
L["student_intro"] = "In this lesson we will find halfway on a number line. We will estimate where numbers go, up to 1,000."


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, NLJ, ARR, PV, BAR_PW  # noqa: E402


def _l(a, b, step, marks=None, labels="all"):
    t = {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels}
    if marks: t["marks"] = marks
    return t


FLOOR = "Make a floor line with tape. Put the end numbers at each end."
HALF = "Fold a paper strip in half to find halfway."

close_gaps(L, {
    "prereq": [
        S(["Share 10 cubes onto 2 plates: 5 each."], ["Draw 10 dots. Draw a line down the middle."], "“Half: 2 equal parts.”", [_l(0, 10, 1, [5])]),
        S(["Share 10 rods onto 2 plates: 5 rods each, 50."], ["Draw a line 0 to 100. Fold it: the middle is 50."], "“Half of 10 tens is 5 tens.”", [_l(0, 100, 10, [50], "ends")]),
        S(["Share 10 flats onto 2 plates: 5 flats each, 500."], ["Draw a line 0 to 1,000. The middle is 500."], "“Half of 10 hundreds is 5 hundreds.”", [_l(0, 1000, 100, [500], "ends")]),
    ],
    "ido": [
        S([FLOOR + " Mark each 100.", "Stand half way between 400 and 500: 450. Then 800 and 900: 850."], ["Draw the line. Ring the 2 hundreds the arrow is between."], "“Halfway between 400 and 500 is 450.”", [_l(0, 1000, 100, [450, 850])]),
        S([HALF + " The fold is 25.", "30 is a little past the fold."], ["Draw a line 0 to 50. Mark 25 in the middle.", "Put 30 just right of 25."], "“More than halfway: closer to 50.”", [_l(0, 50, 5, [25, 30], [0, 25, 50])]),
    ],
    "wedo": [
        S([FLOOR + " 100 to 200, a mark every 10.", "Walk the marks in 10s to each arrow."], ["Count the marks from 100 in 10s."], "“Each mark is 10.”", [_l(100, 200, 10, [120, 185], [100, 150, 200])]),
        S([FLOOR + " 200 to 300. " + HALF, "Stand where each number goes: before or after 250?"], ["Draw the line with 225, 250, 275.", "Put each number near the closest mark."], "“Is it before or after halfway?”", [_l(200, 300, 25, [220, 251, 289])]),
        S([FLOOR + " 0 to 1,000. Mark each 100.", "Each arrow is half way between 2 hundreds."], ["Draw the line. Mark the 100s. Find each middle."], "“Halfway between 300 and 400 is 350.”", [_l(0, 1000, 100, [50, 350, 750], [0, 500, 1000])]),
        S([FLOOR + " 0 to 1,000. Fold to find 500.", "Stand on 300: left of 500. Stand on 800: right."], ["Draw the line. Mark 500 in the middle."], "“Less than 500: left. More: right.”", [_l(0, 1000, 500, [300, 500, 800])]),
    ],
    "youdo": [
        S(["Fold a strip marked 600 and 800 in half.", "The fold is 700."], ["Draw a line 600 to 800. Mark the middle."], "“600, 700, 800: 700 is in the middle.”", [_l(600, 800, 100, [700], "ends")]),
        S([FLOOR + " 300 to 400, a mark every 10.", "Stand on the arrow: count the marks to 300 and to 400."], ["Count the marks from each end."], "“Fewer marks to 300: closer to 300.”", [_l(300, 400, 10, [320], [300, 350, 400])]),
        S([FLOOR + " 0 to 1,000. Fold to find 500.", "Stand on 99, then on 501."], ["Draw the line. Mark 500."], "“501 is 1 more than 500: right.”", [_l(0, 1000, 500, [99, 500, 501])]),
        S([FLOOR + " 300 to 400, a mark every 10.", "Each arrow is half way between 2 marks."], ["Count the marks in 10s to each arrow."], "“Halfway between 310 and 320 is 315.”", [_l(300, 400, 10, [315, 355, 385], [300, 350, 400])]),
        S(["Fold a 0 to 1,000 strip in half, then in half again: 4 parts.", "Each fold is 250 more."], ["Draw the line. Mark 250, 500, 750.", "Put 200, 400, 900 near the closest mark."], "“Each mark is worth 250.”", [_l(0, 1000, 250, [200, 400, 900])]),
        S([FLOOR + " 500 to 600. Fold to find 550."], ["Draw the line. Mark 550.", "506 near 500, 545 near 550, 599 near 600."], "“Which mark is it closest to?”", [_l(500, 600, 50, [506, 545, 599])]),
        S([FLOOR + " 100 to 200.", "109 is just 9 steps from 100."], ["Count 10s from 100: 110 is the first mark."], "“109 is just after 100.”", [_l(100, 200, 10, [109], [100, 150, 200])]),
        S(["Make 2 strips: 0 to 1,000 and 0 to 500.", "Put 400 on each one."], ["400 is a bit less than halfway on the long line.", "On 0 to 500 it is near the end."], "“The same number sits in a different place.”", [_l(0, 1000, 500, [400]), _l(0, 500, 250, [400])]),
    ],
    "exit": [
        S([FLOOR + " 900 to 1,000. Fold to find 950.", "934 is before the fold."], ["Draw the line. Mark 950. Put 934 before it."], "“Less than halfway: closer to 900.”", [_l(900, 1000, 10, [934, 950], [900, 950, 1000])]),
        S(["Fold a 0 to 1,000 strip in half: 500. Fold again: 250."], ["Draw the line. Mark 500, then the middle of 0 and 500."], "“250 is halfway to 500.”", [_l(0, 1000, 250, [250, 500])]),
    ],
}, [
    dict(intro="In this box we find 15 − 6.", steps=["Take 5 to get to 10.", "Take 1 more: 9."], point="Take away to 10 first: 15 − 5 = 10, then 10 − 1 = 9.",
         ell="Frame: “15 − 6 = ___.”", tier2="Use 2 ten frames.", watch="Writing 11. Response: “Count back 6 on a number line.”", tools=[{"k": "tenframe", "count": 10, "count2": 5}, NLJ(0, 15, 1, [[15, 10, "−5"], [10, 9, "−1"]])],
         support=S(["Put 15 counters in 2 ten frames. Take away 5, then 1 more."], ["Draw a line. Jump back 5, then 1."], "“Back to 10, then 1 more.”", [NLJ(0, 15, 1, [[15, 10, "−5"], [10, 9, "−1"]])])),
    dict(intro="In this box we find the group with more money.", steps=["25 + 25 = 50.", "10 + 10 + 10 + 10 = 40.", "50 is more."], point="More coins is not always more money. Count the value.",
         ell="Frame: “___ dirhams is more than ___ dirhams.”", tier2="Use play coins.", watch="Circling the 4 coins. Response: “Count the value, not the coins.”", tools=[{"k": "coins", "coins": [25, 25]}, {"k": "coins", "coins": [10, 10, 10, 10]}],
         support=S(["Count each group with play coins: 50 and 40."], ["Write the total under each group."], "“Count the value.”", [{"k": "coins", "coins": [25, 25]}])),
    dict(intro="In this box we count an array.", steps=["3 rows of 4.", "Count in 4s: 4, 8, 12."], point="3 rows of 4 is 3 × 4 = 12.",
         ell="Frame: “3 rows of 4 is ___.”", tier2="Make the array with counters.", watch="Writing 7. Response: “Count every dot. Count in 4s.”", tools=[ARR(3, 4)],
         support=S(["Make 3 rows of 4 counters. Count in 4s."], ["Draw the array. Count each row."], "“3 fours is 12.”", [ARR(3, 4)])),
    dict(intro="In this box we count in 50s.", steps=["Say 150, 200, 250.", "Each jump is 50.", "250 + 50 = 300."], point="Counting in 50s: 2 jumps of 50 make 100.",
         ell="Frame: “After 250 comes ___.”", tier2="Count in 50s on a 0 to 500 number line.", watch="Writing 260 (added 10). Response: “Each jump is 50.”", tools=[NLJ(0, 500, 50, [[150, 200, "+50"], [200, 250, "+50"], [250, 300, "+50"]])],
         support=S(["Lay 50 dh coins in a row: 150, 200, 250.", "Add one more 50: 300."], ["Draw a line 0 to 500 in 50s.", "Jump 50 from 250."], "“250 and 50 more is 300.”", [NLJ(0, 500, 50, [[150, 200, "+50"], [200, 250, "+50"], [250, 300, "+50"]])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The estimate line (place it, then check) first, then the labelled number line, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}, {"k": "partwhole", "whole": 15, "parts": [6, "?"], "answer": 9}],
        [{"k": "coins", "coins": [25, 25]}, {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": [25, 50], "jumps": [[25, 50, "+25"]]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "grid", "cols": 4, "rows": 3}],
        [{"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": "all", "jumps": [[150, 200, "+50"], [200, 250, "+50"], [250, 300, "+50"]]}, {"k": "countingstick", "step": 50, "ask": [6]}, {"k": "coins", "coins": [50, 50, 50, 50, 50, 50]}],
    ],
    "prereq": [
        [{"k": "estimateline", "from": 0, "to": 10, "n": 5, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5]}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}],
        [{"k": "estimateline", "from": 0, "to": 100, "n": 50, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [{"at": 50, "show": "?"}], "answer": 50}],
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 500, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "marks": [{"at": 500, "show": "?"}], "answer": 500}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}],
    ],
    "ido": [
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 450, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 100, 200, 500, 800, 900, 1000], "marks": [{"at": 450, "show": "?"}, {"at": 850, "show": "?"}], "answers": [450, 850]}, {"k": "flat"}],
        [{"k": "estimateline", "from": 0, "to": 50, "n": 25, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 25, 50], "marks": [25, {"at": 30, "show": "?"}], "answer": 30}],
    ],
    "wedo": [
        [{"k": "estimateline", "from": 100, "to": 200, "n": 120, "half": True, "ticks": "none"}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 110, 150, 200], "marks": [{"at": 120, "show": "?"}, {"at": 185, "show": "?"}], "answers": [120, 185]}],
        [{"k": "estimateline", "from": 200, "to": 300, "n": 250, "half": True, "ticks": "none"}, {"k": "numberline", "from": 200, "to": 300, "step": 25, "labels": "all", "marks": [250]}],
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 50, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [{"at": 50, "show": "?"}, {"at": 350, "show": "?"}, {"at": 750, "show": "?"}], "answers": [50, 350, 750]}],
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 300, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [300, 500, 800]}],
    ],
    "youdo": [
        [{"k": "estimateline", "from": 600, "to": 800, "n": 700, "half": True, "ticks": "none"}, {"k": "numberline", "from": 600, "to": 800, "step": 100, "labels": "ends", "marks": [{"at": 700, "show": "?"}], "answer": 700}],
        [{"k": "estimateline", "from": 300, "to": 400, "n": 320, "half": True, "ticks": "none"}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [320]}],
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 99, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [99, 500, 501]}],
        [{"k": "estimateline", "from": 300, "to": 400, "n": 315, "half": True, "ticks": "none"}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [{"at": 315, "show": "?"}, {"at": 355, "show": "?"}, {"at": 385, "show": "?"}], "answers": [315, 355, 385]}],
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 250, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": [0, 500, 1000], "marks": [{"at": 250, "show": "?"}, {"at": 750, "show": "?"}], "answers": [250, 750]}],
        [{"k": "estimateline", "from": 500, "to": 600, "n": 550, "half": True, "ticks": "none"}, {"k": "numberline", "from": 500, "to": 600, "step": 50, "labels": "all", "marks": [550]}],
        [{"k": "estimateline", "from": 100, "to": 200, "n": 109, "half": True, "ticks": "none"}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [{"at": 109, "show": "?"}], "answer": 109}],
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 400, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [400]}],
    ],
    "exit": [
        [{"k": "estimateline", "from": 900, "to": 1000, "n": 934, "half": True, "ticks": "none"}, {"k": "numberline", "from": 900, "to": 1000, "step": 10, "labels": [900, 950, 1000], "marks": [934, 950]}],
        [{"k": "estimateline", "from": 0, "to": 1000, "n": 250, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": "all", "marks": [250, 500]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}),
        ({"k": "coins", "coins": [25, 25]}, {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": [25, 50], "jumps": [[25, 50, "+25"]]}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}),
        ({"k": "coins", "coins": [50, 50, 50, 50, 50, 50]}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": "all", "jumps": [[150, 200, "+50"], [200, 250, "+50"], [250, 300, "+50"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5]}, [{"k": "estimateline", "from": 0, "to": 10, "n": 5, "half": True, "ticks": "none"}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}]),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [50]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 50, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [{"at": 50, "show": "?"}], "answer": 50}]),
        ([{"k": "base10", "a": 1000, "op": "show"}, {"k": "pvchart", "digits": 1000}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "marks": [{"at": 500, "show": "?"}], "answer": 500}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 100, 200, 500, 800, 900, 1000], "marks": [{"at": 450, "show": "?"}, {"at": 850, "show": "?"}], "answers": [450, 850]}, [{"k": "estimateline", "from": 0, "to": 1000, "n": 450, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 100, 200, 500, 800, 900, 1000], "marks": [{"at": 450, "show": "?"}, {"at": 850, "show": "?"}], "answers": [450, 850]}]),
        ({"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 25, 50], "marks": [25, 30]}, [{"k": "estimateline", "from": 0, "to": 50, "n": 25, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 25, 50], "marks": [25, {"at": 30, "show": "?"}], "answer": 30}]),
    ],
    "wedo": [
        ({"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 110, 150, 200], "marks": [{"at": 120, "show": "?"}, {"at": 185, "show": "?"}], "answers": [120, 185]}, [{"k": "estimateline", "from": 100, "to": 200, "n": 120, "half": True, "ticks": "none"}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 110, 150, 200], "marks": [{"at": 120, "show": "?"}, {"at": 185, "show": "?"}], "answers": [120, 185]}]),
        ({"k": "numberline", "from": 200, "to": 300, "step": 25, "labels": "all", "marks": [250]}, [{"k": "estimateline", "from": 200, "to": 300, "n": 250, "half": True, "ticks": "none"}, {"k": "numberline", "from": 200, "to": 300, "step": 25, "labels": "all", "marks": [250]}]),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [{"at": 50, "show": "?"}, {"at": 350, "show": "?"}, {"at": 750, "show": "?"}], "answers": [50, 350, 750]}, [{"k": "estimateline", "from": 0, "to": 1000, "n": 50, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [{"at": 50, "show": "?"}, {"at": 350, "show": "?"}, {"at": 750, "show": "?"}], "answers": [50, 350, 750]}]),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [300, 500, 800]}, [{"k": "estimateline", "from": 0, "to": 1000, "n": 300, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [300, 500, 800]}]),
    ],
    "youdo": [
        ({"k": "numberline", "from": 600, "to": 800, "step": 100, "labels": "ends", "marks": [700]}, [{"k": "estimateline", "from": 600, "to": 800, "n": 700, "half": True, "ticks": "none"}, {"k": "numberline", "from": 600, "to": 800, "step": 100, "labels": "ends", "marks": [{"at": 700, "show": "?"}], "answer": 700}]),
        ({"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [320]}, [{"k": "estimateline", "from": 300, "to": 400, "n": 320, "half": True, "ticks": "none"}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [320]}]),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [99, 500, 501]}, [{"k": "estimateline", "from": 0, "to": 1000, "n": 99, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [99, 500, 501]}]),
        ({"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [{"at": 315, "show": "?"}, {"at": 355, "show": "?"}, {"at": 385, "show": "?"}], "answers": [315, 355, 385]}, [{"k": "estimateline", "from": 300, "to": 400, "n": 315, "half": True, "ticks": "none"}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [{"at": 315, "show": "?"}, {"at": 355, "show": "?"}, {"at": 385, "show": "?"}], "answers": [315, 355, 385]}]),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": "all", "marks": [200, 400, 900]}, [{"k": "estimateline", "from": 0, "to": 1000, "n": 250, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": [0, 500, 1000], "marks": [{"at": 250, "show": "?"}, {"at": 750, "show": "?"}], "answers": [250, 750]}]),
        ({"k": "numberline", "from": 500, "to": 600, "step": 50, "labels": "all", "marks": [550]}, [{"k": "estimateline", "from": 500, "to": 600, "n": 550, "half": True, "ticks": "none"}, {"k": "numberline", "from": 500, "to": 600, "step": 50, "labels": "all", "marks": [550]}]),
        ({"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [{"at": 109, "show": "?"}], "answer": 109}, [{"k": "estimateline", "from": 100, "to": 200, "n": 109, "half": True, "ticks": "none"}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [{"at": 109, "show": "?"}], "answer": 109}]),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [400]}, [{"k": "estimateline", "from": 0, "to": 1000, "n": 400, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [400]}]),
    ],
    "exit": [
        ({"k": "numberline", "from": 900, "to": 1000, "step": 10, "labels": [900, 950, 1000], "marks": [934, 950]}, [{"k": "estimateline", "from": 900, "to": 1000, "n": 934, "half": True, "ticks": "none"}, {"k": "numberline", "from": 900, "to": 1000, "step": 10, "labels": [900, 950, 1000], "marks": [934, 950]}]),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": "all", "marks": [250, 500]}, [{"k": "estimateline", "from": 0, "to": 1000, "n": 250, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": "all", "marks": [250, 500]}]),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 6 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
        dict(mode='point', prompt='Point to the right one.', correct_when='Points to the two 25 dh coins (50 dirhams, not 40)', tool={'k': 'coins', 'coins': [25, 25]}),
        dict(mode='hold_up', card='number', prompt='Show how many dots with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 (3 × 4 = 12)', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'numberline', 'from': 0, 'to': 500, 'step': 50, 'labels': 'all', 'jumps': [[150, 200, '+50'], [200, 250, '+50'], [250, 300, '+50']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 ÷ 2 with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'ends', 'marks': [{'at': 50, 'show': '?'}], 'answer': 50}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 ÷ 2 with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): 500', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'ends', 'marks': [{'at': 500, 'show': '?'}], 'answer': 500}),
    ],
    "ido": [
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[440, 450, 460], answer=450, correct_when='Points to or taps 450: 450 · 850 (halfway between 400 and 500, and between 800 and 900)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': [0, 100, 200, 500, 800, 900, 1000], 'marks': [{'at': 450, 'show': '?'}, {'at': 850, 'show': '?'}], 'answers': [450, 850]}),
        dict(mode='build', prompt='Use the number line to show an arrow.', correct_when='Builds it: Halfway is 25. 30 is more than halfway, so it is closer to 50. The arrow goes just right ...', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': [0, 25, 50], 'marks': [25, {'at': 30, 'show': '?'}], 'answer': 30}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[110, 120, 130], answer=120, correct_when='Points to or taps 120: 120 · 185 (halfway between 180 and 190)', tool={'k': 'numberline', 'from': 100, 'to': 200, 'step': 10, 'labels': [100, 110, 150, 200], 'marks': [{'at': 120, 'show': '?'}, {'at': 185, 'show': '?'}], 'answers': [120, 185]}),
        dict(mode='build', prompt='Use the number line to show arrows.', correct_when='Builds it: 220: just before 225 · 251: just after 250 · 289: past 275, close to 300', tool={'k': 'numberline', 'from': 200, 'to': 300, 'step': 25, 'labels': 'all', 'marks': [250]}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[40, 50, 60], answer=50, correct_when='Points to or taps 50: 50 · about 350 · about 750 (each is halfway between two hundreds)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': [0, 500, 1000], 'marks': [{'at': 50, 'show': '?'}, {'at': 350, 'show': '?'}, {'at': 750, 'show': '?'}], 'answers': [50, 350, 750]}),
        dict(mode='point', prompt='Point to left or right.', at='left', correct_when='Points to 300 is to the left · 800 is to the right', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 500, 'labels': 'all', 'marks': [300, 500, 800]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 (number cards, arrow cards or base ten): 700', tool={'k': 'numberline', 'from': 600, 'to': 800, 'step': 100, 'labels': 'ends', 'marks': [{'at': 700, 'show': '?'}], 'answer': 700}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[290, 300, 310], answer=300, correct_when='Points to or taps 300: 300 (the arrow is at 320)', tool={'k': 'numberline', 'from': 300, 'to': 400, 'step': 10, 'labels': [300, 350, 400], 'marks': [320]}),
        dict(mode='point', prompt='Point to left or right.', at='left', correct_when='Points to 99: left · 501: right (just after halfway)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 500, 'labels': 'all', 'marks': [99, 500, 501]}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[314, 315, 316], answer=315, correct_when='Points to or taps 315: 315 · about 355 · about 385 (each interval is worth 10)', tool={'k': 'numberline', 'from': 300, 'to': 400, 'step': 10, 'labels': [300, 350, 400], 'marks': [{'at': 315, 'show': '?'}, {'at': 355, 'show': '?'}, {'at': 385, 'show': '?'}], 'answers': [315, 355, 385]}),
        dict(mode='build', prompt='Use the number line to show arrows.', correct_when='Builds it: 250. Marks are 250, 500, 750. 200: just before 250 · 400: between 250 and 500, closer to ...', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 250, 'labels': [0, 500, 1000], 'marks': [{'at': 250, 'show': '?'}, {'at': 750, 'show': '?'}], 'answers': [250, 750]}),
        dict(mode='build', prompt='Use the number line to show arrows.', correct_when='Builds it: 506: very close to 500 · 545: just before 550 (halfway) · 599: right next to 600', tool={'k': 'numberline', 'from': 500, 'to': 600, 'step': 50, 'labels': 'all', 'marks': [550]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dawood right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 109 is only 9 more than 100, so it goes just after 100, not near 200.', tool={'k': 'numberline', 'from': 100, 'to': 200, 'step': 10, 'labels': [100, 150, 200], 'marks': [{'at': 109, 'show': '?'}], 'answer': 109}),
        dict(mode='build', prompt='Use the tool to make an arrow for the same number on the other line.', correct_when='Builds it: 400 (a little less than halfway to 1,000). On 0 to 500, 400 is near the end: 100 before ...', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 500, 'labels': 'all', 'marks': [400]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[900, 1000], answer=900, correct_when='Points to or taps 900: 900 (halfway is 950; 934 is less than halfway)', tool={'k': 'numberline', 'from': 900, 'to': 1000, 'step': 10, 'labels': [900, 950, 1000], 'marks': [934, 950]}),
        dict(mode='build', prompt='Use the number line to show an arrow.', correct_when='Builds it: Less than halfway: halfway between 0 and 500 (a quarter of the way). It is an estimate ...', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 250, 'labels': 'all', 'marks': [250, 500]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the interval and the two hundreds are found; students write the halfway number
add_problem(L, "wedo", dict(wide=True, prompt="Write the missing number.", svg=nl(0, 1000, 10, labels=[0, 100, 500, 1000], arrows=[(650, None)]),
                            work=frame("Each interval is 100. The arrow is halfway between 600 and 700."), a="650",
                            notes="Partly worked: the interval and the two hundreds are found. Students write the halfway number."),
            dict(intro="In this problem we finish the last step.", point="The steps are done: each interval is 100, and the arrow is halfway between 600 and 700. Half of 100 is 50, so 650.",
                 steps=["Read the line together: each interval is 100.", "The arrow is halfway between 600 and 700.", "Half of 100 is 50. Students write 650."],
                 say="“The arrow is halfway between 600 and 700. What is halfway?”", student="“The arrow points to 650.”",
                 ell="Frame: “Halfway between 600 and 700 is ___.”", tier2="Fold a paper strip from 600 to 700 in half.", watch="Writing 600 or 700. Response: “It is not on a mark. It is halfway.”",
                 stuck="Reteach the prerequisite: halfway. Half of 10 is 5, half of 100 is 50. Fold a paper strip in half.",
                 tools=[_l(600, 700, 10, [{"at": 650, "show": "?"}], "ends")]),
            S([HALF + " 600 to 700.", "The fold is 650."], ["Draw 600 and 700. Mark the middle: 650."], "“Half of 100 is 50.”", [_l(600, 700, 10, [650], "ends")]),
            best=[_l(600, 700, 10, [{"at": 650, "show": "?"}], "ends"), {"k": "estimateline", "from": 600, "to": 700, "n": 650, "half": True, "ticks": "none"}],
            tools=(_l(600, 700, 10, [650], "ends"), {"k": "estimateline", "from": 600, "to": 700, "n": 650, "half": True, "ticks": "none"}),
            nopencil=dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[600, 650, 700], answer=650, correct_when='Shows 650: 650', tool=_l(600, 700, 10, [650], "ends")),
            at=0)
# decision 7: 3 ★ "Find halfway" problems in a row; "closer" and "left or right" follow as ★★
for (_a, _b), _at in (((200, 400), 1), ((100, 200), 2)):
    _m = (_a + _b) // 2
    add_problem(L, "youdo", dict(stars=1, prompt=f"Find halfway between {_a} and {_b}.", svg=nl(_a, _b, 2, labels="ends", red=[_m], **H), work=frame(f'Halfway is {BOX}'), a=str(_m)),
                dict(intro=f"In this problem we find halfway between {_a} and {_b}.", steps=[f"{_b} − {_a} = {_b - _a}.", f"Half of {_b - _a} is {(_b - _a) // 2}.", f"{_a} + {(_b - _a) // 2} = {_m}."],
                     point="★ Halfway is half of the gap, added to the start.", tell="“Find the gap first. Then half of it.”", ell=f"Frame: “Halfway is ___.”",
                     tier2="Fold a paper strip in half.", watch=f"Writing {(_b - _a) // 2} (half the gap only). Response: “Add it to {_a}.”",
                     stuck="Reteach the prerequisite: halfway. Half of 10 is 5, half of 100 is 50, half of 200 is 100.",
                     tools=[_l(_a, _b, (_b - _a) // 10, [{"at": _m, "show": "?"}], "ends")]),
                S([HALF + f" {_a} to {_b}.", f"The fold is {_m}."], [f"Draw {_a} and {_b}. Mark the middle: {_m}."], f"“Halfway between {_a} and {_b} is {_m}.”", [_l(_a, _b, (_b - _a) // 10, [_m], "ends")]),
                best=[{"k": "estimateline", "from": _a, "to": _b, "n": _m, "half": True, "ticks": "none"}, _l(_a, _b, (_b - _a) // 10, [{"at": _m, "show": "?"}], "ends")],
                tools=(_l(_a, _b, (_b - _a) // 10, [_m], "ends"), {"k": "estimateline", "from": _a, "to": _b, "n": _m, "half": True, "ticks": "none"}),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[_a, _m, _b], answer=_m, correct_when=f'Shows {_m}: {_m}', tool=_l(_a, _b, (_b - _a) // 10, [_m], "ends")),
                at=_at)
for _i in (3, 4): set_stars(L["youdo"][_i], 2)
_HW = "Reteach the prerequisite: halfway. Half of 10 is 5, half of 100 is 50. Fold a paper strip in half."
_CL = "Reteach the prerequisite: closer to. Walk a floor line: count the steps to each end."
_IV = "Reteach the prerequisite: count the intervals, then find what each is worth."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: half of a small number. Share 10 cubes onto 2 plates."), (None, _HW), (None, _HW)],
    "ido": [(None, _HW), (None, _HW)],
    "wedo": [(None, None), (None, _IV), (None, _CL), (None, _HW), (None, _HW)],
    "youdo": [(None, _HW), (None, None), (None, None), (None, _CL), (None, _HW), (None, _IV), (None, _IV), (None, _CL),
              (None, "Reteach the prerequisite: 109 is 100 and 9 more. Build it with base 10."), (None, _HW)],
    "exit": [("“Read it yourself. Find halfway first.”", _HW), ("“Read it yourself. Is it closer to the start or the end?”", _CL)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Find halfway" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
