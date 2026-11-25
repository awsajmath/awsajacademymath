"""Kindergarten · Count within 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 1 teaching slides, worksheet, TA pre-teach, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two ten frames for the "10 and a bit" of teen
numbers, big number tracks with boxes to fill, rows of pictures and a scattered set to count (CCSS test K.CC.B.5).
Built by year batch yb37 in the new design (warm4, intros, tools, test formats)."""
from defs._yb37 import stack_svgs, _gd, fr, frs, big, Wm, vis, pick, choices, scat_pics, warm_guide, big_boxes, finish
from defs._w07_k import frames20, objs
from defs._k_w09 import trk
from defs.k_number_bonds_to_10 import wshapes

T = lambda vals, **k: trk(vals, cell=k.pop("cell", 64), h=64, fs=30, **k)

L = dict(
    id="K_Count_within_20", warm_h=30, check_h=46,
    tools=["numbertrack", "tenframe", "counters", "numcards"],
    grade="Kindergarten",
    title="Count within 20",
    ican="I can count to 20 and say the numbers in order.",
    ccss="K.CC.A.1, K.CC.A.2, K.CC.B.5",
    wrm="WRM Year 1 · Spring Block 1 · Step 1",
    student_intro="In this lesson we will count to 20 and back, and count objects to 20.",
    warm4=[
        Wm(f'How many counters?{vis(frames20(7, cell=30))}{fr("{B}")}', "7", "How many counters on the ten frame?", "Count", "fluency"),
        Wm(f'Count on.{vis(trk([6, 7, 8, None], cell=58, h=56, fs=28))}', "9", "Count on: 6, 7, 8, ___", "Count on", "last week"),
        Wm(f'Circle the <b>triangle</b>.{vis(wshapes("circle", "tri", "square"))}', "the triangle (2nd shape)", "Circle the triangle.", "Shape", "last month"),
        Wm(f'4 apples and 2 apples.{vis(objs("apple", 6, per=6, s=34))}{fr("{B} apples")}', "6", "4 apples and 2 apples. How many in all?",
           "Add", "last term"),
    ],
    prereq=[
        dict(q=f'How many stars?{vis(objs("star", 8, per=4, s=26))}{fr("{B}")}', a="8", slide="Count the stars. How many?"),
        dict(q=f'What number comes<br><b>after</b> 9? Circle.{choices([8, 10])}', a="10", slide="What number comes after 9: 8 or 10?"),
        dict(q=f'Circle the number <b>ten</b>.{choices([1, 10, 0])}', a="10", slide="Circle the number ten: 1, 10 or 0."),
    ],
    intro=dict(
        vocab=[("count", "say 1 number for each object"), ("after", "the next number: 13 comes after 12"),
               ("before", "the number just behind: 11 comes before 12")],
        svg=frames20(14, cell=40),
        rule="Teen numbers are 10 and some more. A full ten frame is 10. 10 and 4 more is 14.",
        stem="There are ___. The number after ___ is ___. The number before ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the counters. Start at 10.", svg=frames20(14, cell=40),
             work=fr("10 and 4 more is {B}."), a="14"),
        dict(wide=True, prompt="Count on. Fill in the track.", svg=T([10, 11, 12, None, 14, None, 16]),
             work="", a="13 and 15"),
    ],
    wedo=[
        dict(wide=True, prompt="Count back. Fill in the track.", svg=T([18, 17, None, None, 14])
             , work="", a="16 and 15"),
        dict(wide=True, prompt="Count the cubes. Write the number.", svg=frames20(17, cell=44, col="#2f6fd1"),
             work=fr("There are {B} cubes."), a="17"),
        dict(prompt="Ron counts: 13, 14, 15, 16, 18, 19. Which number did Ron miss? Circle it.",
             work=choices([12, 17, 20]), a="17"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count on. Then count back. Fill in the tracks.",
             svg=stack_svgs(T([10, 11, 12, None, None], cell=60), T([20, 19, None, None, None], cell=60), gap=22), work="", a="13, 14. 18, 17, 16."),
        dict(stars=2, wide=True, prompt="Count the frogs. Write how many.", svg=scat_pics("frog", 11, w=600, h=170, s=44),
             work=fr("There are {B} frogs."), a="11"),
        dict(stars=3, wide=True, prompt="Circle the number <b>after</b> 15. Then circle the number <b>before</b> 20.",
             work=fr("After 15:") + choices([14, 16, 51]) + fr("Before 20:") + choices([19, 21, 2]), a="16. 19."),
        dict(stars=3, prompt="Jo counts back from 16 to 10. Circle all the numbers Jo says.", work=choices([15, 19, 13, 17, 12]),
             a="15, 13 and 12"),
        dict(stars=3, wide=True, prompt="Count the counters. Write the number.", svg=frames20(18, cell=44),
             work=fr("There are {B} counters."), a="18 (not 81)"),
    ],
    exit=[
        dict(wide=True, prompt="Fill in the track.", svg=T([16, 17, None, None, 20]), work="", a="18 and 19"),
        dict(wide=True, prompt="Count the counters. Write the number.", svg=frames20(15, cell=26), work=fr("{B} counters"), a="15"),
    ],
)

# ---------- Guide D (Y1 Spr B1 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 1 · Count within 20"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We count forward and back to 20, and count objects to 20, seeing each teen number as 10 and some more: “10 and 4 more is 14.”</p>
<div class="dnm"><b>Do not miss:</b> 11, 12, 13 and 15 do not sound like 1, 2, 3 and 5. Say “ten and 1 more is eleven”. Write the 1 (the ten) first: 16, not 61.</div>
<h4>Key model</h4><p>Two ten frames (a full ten and some more) and a 0 to 20 number track.</p>
<h4>Avoid</h4><p>“Fiveteen” and “twoteen”: practise the real names out loud every day.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count a ten frame (fluency), count on (last week), shapes (last month), add (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 8 stars.</li><li>10 comes after 9.</li><li>Read the number 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count 10 objects one to one, work on counting to 10 with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count</b> = say 1 number for each object</li><li><b>after</b> = the next number</li><li><b>before</b> = the number just behind</li></ul>
<h4>Teacher words</h4><ul><li>“A full ten frame is 10. How many more?”</li><li>“What number comes after ___?”</li><li>“What number comes before ___?”</li></ul>
<h4>Routine</h4><p>Touch and say → full ten frame is 10 → count on the rest → say the last number → write it, the 1 first.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>14 on two ten frames: “10 and 4 more is 14.”</li><li>Count on along a track from 10 to 16 (on the board, with the class).</li></ol>
<h4>Watch for</h4><ul><li><b>Counting from 1 every time:</b> “The full frame is 10. Start at 10.”</li><li><b>“Fiveteen”:</b> say it together: “fifteen”.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>I count, you count: A says a number, B says the next one. Then count back.</p>
<h4>Watch for</h4><ul><li><b>Missing 17 when counting on:</b> point to each box on the track and say each number.</li></ul>
<h4>If stuck</h4><p>Use a number track and a finger. Move the finger one box for each number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number tracks and counters on every table. For the frogs: cross off each frog as you count it.</p>
<h4>Skip if overloaded</h4><p>Protect: count objects to 20 and count on. Leave counting back from 16 (★★★) until counting on is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Track 16 to 20: says the numbers in order.</li><li>15 on ten frames: counts on from 10.</li></ul>
<h4>Show call</h4><p>Show a student's 61. “Say the number. Which digit do we write first?” (The 1: the ten.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___.” “The number after ___ is ___.” “The number before ___ is ___.”</p><h4>Support</h4><p>Two ten frames, counters, a 0 to 20 number track, number cards.</p>""",
}
L["warm_guide"] = warm_guide("A ten frame for box 1; a number track for box 2; shape cards for box 3; real apples or counters for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count, after and before.",
                       point="A teen number is a full ten and some more: 14 is 10 and 4 more. So we start counting at 10, not 1.",
                       ell="Say each word with a gesture: touch for count, step forward for after, step back for before. Students echo.",
                       student="“10 and 4 more is 14.” Choral, partner, alone.",
                       tier2="Real ten frames and counters: fill one frame, then add 4 more one at a time.",
                       watch="Students who say “fourteen” but write 41. Response: “Fourteen is 1 ten and 4 ones. Write the 1 first.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count 8 stars.", point="Touch each star once and say one number. The last number is how many.",
        say="“Touch and count. What is the last number?”", ell="Frame: “There are 8 stars.”", tier2="Cross off each star as you count it.",
        watch="Counting a star twice. Response: “Touch it, say it, cross it off.”", tools=[{"k": "counters", "n": 8, "rows": 4}]),
    _gd(intro="In this problem we find the number after 9.", point="After means the next number when we count: 9, 10.",
        say="“Count with me: 7, 8, 9 ...”", ell="Gesture: step forward for after.", tier2="Number track: put a finger on 9 and move 1 box.",
        watch="Circling 8. Response: “8 is before 9. After means the next one.”", tools=[{"k": "numbertrack", "from": 0, "to": 10, "marker": 9}]),
    _gd(intro="In this problem we find the number ten.", point="Ten is written with 2 digits: a 1 and a 0. A full ten frame is 10.",
        say="“Which card says ten? It has a 1 and a 0.”", ell="Frame: “This is ten.” Show 10 fingers.", tier2="Fill a real ten frame with 10 counters, then show the 10 card.",
        watch="Circling 1 or 0. Response: “Ten needs both digits: 1 and 0.”",
        stuck="Gate: if a student cannot count 10 one to one, practise counting to 10 with counters first.",
        tools=[{"k": "tenframe", "count": 10}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count 14 counters.", point="The top frame is full: 10. Count on: 11, 12, 13, 14. 10 and 4 more is 14.",
        steps="1. Point to the full frame: “10.” 2. Count on: 11, 12, 13, 14. 3. Say: “10 and 4 more is 14.”",
        say="“I do not count from 1. The full frame is 10.”", student="“10 and 4 more is 14.”",
        ell="Point to each counter as you say the number. Students echo.", tier2="Students copy it with real ten frames and counters.",
        watch="Writing 41. Response: “Fourteen: 1 ten and 4 ones. Write the 1 first.”", tools=[{"k": "tenframe", "count": 10, "count2": 4, "frames": 2}]),
    _gd(intro="In this problem we count on along a track.", point="Each box is the next number. 12, then 13. 14, then 15.",
        steps="1. Put a finger on 10. 2. Move one box and say each number. 3. Write the number in each empty box.",
        say="“What comes after 12?”", student="“The number after 12 is 13.”",
        ell="Choral count 10 to 16. Frame: “After ___ comes ___.”", tier2="A real number track; move a counter one box at a time.",
        watch="Saying “twoteen” or skipping 15. Response: “Say it with me: thirteen, fourteen, fifteen.”",
        tools=[{"k": "numbertrack", "from": 10, "to": 16, "hide": [13, 15]}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count back along a track.", point="Count back: each box is 1 less. 18, 17, 16, 15, 14.",
        say="“Count back with me: 18, 17 ...”", ell="Gesture: step back for each number. Frame: “Before 17 comes ___.”",
        tier2="Number track: finger on 18, move back one box at a time.", watch="Writing 19 (counting on). Response: “Back means smaller numbers.”",
        tools=[{"k": "numbertrack", "from": 18, "to": 14, "hide": [16, 15]}]),
    _gd(intro="In this problem we count 17 cubes.", point="10 and 7 more is 17. Start at 10, count on 7.",
        say="“The full frame is 10. Count on.”", ell="Frame: “There are 17 cubes.”", tier2="Cover the full frame: “That is 10.” Then count on.",
        watch="Writing 71. Response: “Seventeen is 1 ten and 7 ones. The 1 goes first.”", tools=[{"k": "tenframe", "count": 10, "count2": 7, "frames": 2}]),
    _gd(intro="In this problem we find the number Ron missed.", point="Counting on, every number comes once: 16, 17, 18.",
        say="“Count with me from 13. Listen for every number.”", ell="Frame: “Ron missed ___.”", tier2="Point along a number track as the class counts.",
        watch="Circling 20. Response: “Ron stopped at 19. What is between 16 and 18?”", tools=[{"k": "numbertrack", "from": 13, "to": 19, "hide": [17]}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count on from 10 and back from 20.", point="★ On: each box is 1 more (13, 14). Back: each box is 1 less (18, 17, 16).",
        steps="1. Read the first track: 10, 11, 12. 2. Say and write the next numbers. 3. Read the second track: 20, 19. 4. Say and write the numbers before.",
        tell="“Track 1 goes up. Track 2 goes down. Say the numbers out loud.”", ell="Frames: “After 12 comes ___.” “Before 19 comes ___.”",
        tier2="A number track and a finger: forward for track 1, back for track 2.",
        watch="Writing 21 on the back track. Response: “Back means smaller numbers.”",
        tools=[{"k": "numbertrack", "from": 10, "to": 14, "hide": [13, 14]}, {"k": "numbertrack", "from": 20, "to": 16, "hide": [18, 17, 16]}]),
    _gd(intro="In this problem we count frogs that are not in rows.", point="★★ When objects are spread out, mark each one so we count it once: 11 frogs.",
        steps="1. Start at the top. 2. Cross off each frog as you say a number. 3. Check every frog is crossed. 4. Write the last number.",
        tell="“The frogs are not in rows. Cross off each frog as you count it.”", ell="Frame: “There are ___ frogs.”",
        tier2="Put a counter on each frog, then move the counters into a ten frame and count.",
        watch="Counting a frog twice or missing one. Response: “Cross it off. Every frog gets one number.”",
        tools=[{"k": "dots", "n": 10, "layout": "scatter"}, {"k": "tenframe", "count": 10, "count2": 1, "frames": 2}]),
    _gd(intro="In this problem we find the number after 15 and the number before 20.",
        point="★★★ After is the next number (15, 16). Before is the number just behind (19, 20).",
        steps="1. Say 15, then the next number. Circle it. 2. Count to 20. Which number did you say just before 20? Circle it.",
        tell="“51 is not after 15, and 21 is not before 20. Look at both digits.”", ell="Gestures: step forward for after, step back for before.",
        tier2="Number track: finger on 15, move 1 box forward; finger on 20, move 1 box back.",
        watch="Circling 51 or 21. Response: “Find it on the track. Is it next to 15? Is it just behind 20?”",
        tools=[{"k": "numbertrack", "from": 10, "to": 20, "marker": 15}]),
    _gd(intro="In this problem we circle all the numbers Jo says.", point="★★★ Counting back from 16 to 10: 15, 14, 13, 12, 11. So 15, 13 and 12.",
        steps="1. Count back from 16 to 10 out loud. 2. Look at each card. 3. Did Jo say it? Circle it.", tell="“Circle more than one number.”",
        ell="Teach “circle all”. Read each card aloud.", tier2="Number track 10 to 16: point and count back.",
        watch="Circling 17 or 19. Response: “Jo starts at 16. Does Jo say 17?”", reveals="Knows which numbers are in a count. Skip if overloaded.",
        tools=[{"k": "numbertrack", "from": 16, "to": 10}]),
    _gd(intro="In this problem we count 18 counters.", point="★★★ 10 and 8 more is 18. Write the 1 first.",
        steps="1. Full frame: 10. 2. Count on 8: 11 to 18. 3. Write 18: the 1 first.", tell="“Eighteen: you hear the 8 first, but you write the 1 first.”",
        ell="Frame: “There are 18 counters.”", tier2="Cover the full frame, say 10, count on.",
        watch="Writing 81. Response: “Eighteen is 1 ten and 8 ones. The ten goes first.”", tools=[{"k": "tenframe", "count": 10, "count2": 8, "frames": 2}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we fill in the track.", point="16, 17, 18, 19, 20.", reveals="Says the numbers to 20 in order.",
        ell="Read the numbers aloud.", tier2="Allow a number track.", watch="Skipping a number. Note it; practise I count, you count."),
    _gd(intro="In this problem we count 15 counters.", point="10 and 5 more is 15.", reveals="Counts on from 10 and writes a teen number.",
        ell="Read it aloud.", tier2="Allow counters.", watch="Writing 51. Note it; reteach “the 1 first”."),
]): p["guide"] = g
L["ido"].pop(1)  # counting on along a track is shown on the Learn slide and practised in We Do 1 (count back) and You Do 2
L["wedo"].pop(1)  # counting a teen number on ten frames is modelled in I Do 1 and practised in You Do 6; keeps K at 4 pages
big_boxes(L)
finish(L)
