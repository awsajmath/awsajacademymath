"""Kindergarten · 1 more, 1 less.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 8 teaching slides, worksheet, TA pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: ten frames with the new counter
in yellow or the taken counter crossed out, base 10, big number tracks and a 1 less | Number | 1 more table."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import BOX, SBOX, choices
from defs._k_w09 import tfn, b10, trk, lmt, ml3, fr, frs, TF
from defs._k_w13 import pw
from defs._yb18 import gd as _gd, upgrade, nc, big, wq, Wm, nl20, pattern, group
_tfn, _trk = tfn, trk
tfn = lambda *a, **k: _tfn(*a, **k) if k.get("write") else nc(_tfn(*a, **k))
trk = lambda vals, **k: nc(_trk(vals, **k)) if None not in vals else _trk(vals, **k)   # a display track (no blanks) is a picture



MORE = "1 more is {B}"
LESS = "1 less is {B}"

L = dict(
    id="K_1_more_1_less", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "rod", "cube", "hundred"],
    grade="Kindergarten",
    title="1 more, 1 less",
    ican="I can find 1 more and 1 less than a number to 50.",
    ccss="K.CC.B.4",
    wrm="WRM Year 1 · Spring Block 3 · Step 8",
    warm_domains=["Words", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'Circle the number <b>seven</b>.{choices([1, 7, 4])}', a="7", slide="Which number is seven: 1, 7 or 4?"),
             high=dict(q=f'Circle the number <b>fifteen</b>.{choices([50, 15, 5])}', a="15", slide="Which number is fifteen: 50, 15 or 5?")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([4, 9])}', a="9", slide="Which is bigger: 4 or 9?"),
             high=dict(q=f'Circle the <b>smaller</b> number.{choices([18, 15])}', a="15", slide="Which is smaller: 18 or 15?")),
        dict(low=dict(q=f'Circle the <b>triangle</b>.<div class="vis">{svg.shapes_row()}</div>', a="the triangle", slide="Circle the triangle."),
             high=dict(q=f'Circle the <b>2</b> triangles.<div class="vis">{wshapes("tri", "square", "tri_thin")}</div>', a="the 1st and 3rd shapes", slide="Circle the 2 triangles.")),
        dict(low=dict(q=f'Circle the <b>longer</b> line.<div class="vis">{wlines(200, 110)}</div>', a="the top line", slide="Circle the longer line."),
             high=dict(q=f'Circle the <b>shortest</b> line.<div class="vis">{wlines(150, 200, 90)}</div>', a="the bottom line", slide="Circle the shortest line.")),
    ],
    prereq=[
        dict(q=f'1 more than 12?<div class="vis">{tfn(12, cell=24, frames=2)}</div><p class="big">{SBOX}</p>', a="13", slide="1 more than 12 is ___"),
        dict(q=f'<div class="vis">{b10(34, s=10)}</div><p class="big">{SBOX} tens {SBOX} ones</p>', a="3 tens 4 ones", slide="How many tens? How many ones?"),
        dict(q=f'<div class="vis">{trk([27, 28, 29, None], cell=46, h=46, fs=22)}</div>What comes after 29?', a="30", slide="What comes after 29?"),
    ],
    intro=dict(
        vocab=[("1 more", "count on 1"), ("1 less", "count back 1"), ("before · after", "1 less · 1 more")],
        svg=trk([33, 34, 35, 36, 37], cell=72, h=66, fs=32, ring=(35,)),
        rule="1 more: step 1 to the right (36). 1 less: step 1 to the left (34).",
        stem="1 more than ___ is ___. 1 less than ___ is ___.",
    ),
    ido=[
        dict(prompt="What is 1 more than 35?", svg=tfn(35, cell=30, per=2, add=1), work=fr(MORE), a="1 more than 35 is 36.",
             notes="DO: Count the full frames: 10, 20, 30. Then 31 to 35. Add 1 yellow counter. SAY: '35 and 1 more is 36. 1 more than 35 is 36.'"),
        dict(prompt="What is 1 less than 35?", svg=tfn(35, cell=30, per=2, take=1), work=fr(LESS), a="1 less than 35 is 34.",
             notes="DO: Cross out 1 counter. SAY: 'I take 1 away. 1 less than 35 is 34.' ASK: 'Which digit changed? The ones: 5 to 4. The tens stay 3.'"),
        dict(prompt="Find 1 less and 1 more than 43.", svg=ml3(43), work=frs(LESS, MORE), a="1 less than 43 is 42. 1 more than 43 is 44.",
             notes="DO: Make 43 with base 10: 4 tens, 3 ones. Take 1 cube: 42. Put it back and add 1 cube: 44. SAY: 'Add a ONE, not a ten.'"),
    ],
    wedo=[
        dict(prompt="What is 1 more than 46? Use the track.", svg=trk(list(range(43, 50)), cell=56, h=54, fs=26, ring=(46,)),
             work=fr("1 more is {B}"), a="47 is 1 more than 46.",
             notes="ASK: 'Where is 46? 1 more is 1 step to the right.' Partners: finger on 46, step 1 right, say: '47 is 1 more than 46.'"),
        dict(prompt="What is 1 less than 39? Use the track.", svg=trk(list(range(35, 42)), cell=56, h=54, fs=26, ring=(39,)),
             work=fr("1 less is {B}"), a="38 is 1 less than 39.",
             notes="ASK: '1 less is 1 step which way?' (left). Finger on 39, step 1 left. Partners say: '38 is 1 less than 39.'"),
        dict(prompt="What is 1 more than 49?", svg=tfn(49, cell=28, per=2, add=1), work=fr(MORE), a="1 more than 49 is 50.",
             notes="ASK: 'The yellow counter fills the frame. How many full frames now? 5. That is 50.' SAY: 'Here the tens digit changes too: 49, 50.'"),
        dict(prompt="What is 1 less than 20?", svg=tfn(20, cell=28, per=2, take=1), work=fr(LESS), a="1 less than 20 is 19.",
             notes="ASK: 'Is it 29? No! 1 less is smaller.' Count back: 20, 19. SAY: 'Take 1 from a full frame. 1 full ten and 9: 19.'"),
    ],
    youdo=[
        dict(stars=1, prompt="17 counters. Add 1 more. How many now?", svg=tfn(17, cell=32, per=2, add=1), work=fr(MORE), a="1 more than 17 is 18."),
        dict(stars=1, prompt="22 counters. Take 1 away. How many now?", svg=tfn(22, cell=30, per=2, take=1), work=fr(LESS), a="1 less than 22 is 21."),
        dict(stars=1, prompt="What is 1 more and 1 less than 14? Use the track.", svg=trk(list(range(11, 18)), cell=56, h=54, fs=26, ring=(14,)),
             work=frs("1 more: {B}", "1 less: {B}"), a="15 and 13"),
        dict(stars=2, prompt="Fill in the table.", svg=lmt([(None, 31, None), (None, 45, None)]), a="30, 31, 32 · 44, 45, 46"),
        dict(stars=2, prompt="Write 1 less and 1 more.", svg=ml3(38, s=11), a="37 and 39"),
        dict(stars=2, prompt="Make each number.", work=frs("1 more than 26 is {B}.", "1 more than 36 is {B}.", "1 less than 41 is {B}.", "1 less than 10 is {B}."),
             a="27 · 37 · 40 · 9"),
        dict(stars=3, prompt="Fill in the missing numbers.", svg=svg.stack(trk(list(range(22, 29)), cell=50, h=46, fs=23), trk(list(range(38, 45)), cell=50, h=46, fs=23), gap=12),
             work=frs("1 more than {B} is 24.", "1 less than {B} is 27.", "1 more than {B} is 42."), a="23 · 28 · 41"),
        dict(stars=3, prompt="Kim says: “My number has 3 tens. 1 more than my number has 1 one.” What is Kim's number?",
             svg=trk(list(range(28, 33)), cell=62, h=56, fs=28), work=choices([29, 30, 31]), a="30. 3 tens, and 1 more is 31."),
    ],
    exit=[
        dict(wide=True, prompt="Fill in the numbers.", svg=svg.stack(trk(list(range(26, 33)), cell=56, h=50, fs=25), trk(list(range(36, 43)), cell=56, h=50, fs=25), gap=12),
             work=frs("1 more than 29: {B}", "1 less than 40: {B}"), a="30 and 39"),
        dict(wide=True, prompt="1 more than 34 is ___. Which digit changed?", svg=b10(34, s=12, add=1),
             work=fr(MORE) + '<p class="frame">The <span class="pick">tens</span> <span class="pick">ones</span> digit changed.</p>',
             a="35. The ones digit changed."),
    ],
)

# ---------- Guide D (Y1 Spr B3 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 8 · 1 more, 1 less"
L["guide_url"] = "https://drive.google.com/file/d/1KankSyG_R1Ef48N7N13M8g8NN-oL7tpR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>1 more counts on one, 1 less counts back one: “1 more than 35 is 36. 1 less than 35 is 34.”</p>
<div class="dnm"><b>Do not miss:</b> add or take a ONE, not a ten. Usually only the ones digit changes, but at a ten the tens digit changes too: 1 more than 29 is 30, 1 less than 40 is 39.</div>
<h4>Key model</h4><p>Ten frames and base 10 (add or take one), then the number track (one step right or left).</p>
<h4>Avoid</h4><p>Mixing 1 more with 10 more. Do not say “just change the ones digit”: it fails at 29 and 40.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: number words, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 more within 20: 1 more than 12 is 13.</li><li>Tens and ones to 50: 34 is 3 tens 4 ones.</li><li>Count on one: after 29 comes 30.</li></ul>
<div class="dnm"><b>Gate:</b> if 1 more and 1 less within 20 is shaky, stay there. Run the TA pre-teach: make 12 on ten frames, add one (13); make 17, take one (16).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>1 more</b> = count on 1 (after)</li><li><b>1 less</b> = count back 1 (before)</li><li><b>before · after</b>: point left for before, right for after</li></ul>
<h4>Teacher words</h4><ul><li>“How can you find 1 more? 1 less?”</li><li>“Which digit changes? Why?”</li><li>“Is it only ever the ones digit that changes?”</li></ul>
<h4>Routine</h4><p>Make it, add or take one, say it, write it. Keep a 1 less | Number | 1 more board up.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make the number on ten frames or base 10.</li><li>1 more: add one. 1 less: take one.</li><li>Say “1 more than ___ is ___.”</li><li>Ask “Which digit changed?”</li></ol>
<h4>Watch for</h4><ul><li><b>Adds a ten (1 more than 43 is 53):</b> “1 more is ONE cube, not a stick.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Finger on the number. 1 more: step right. 1 less: step left. Partner says the stem.</p>
<h4>Watch for</h4><ul><li><b>1 less than 20 is 29:</b> “Is 29 smaller than 20? Count back: 20, 19.”</li><li><b>1 more than 49 is 40:</b> “The frame is full now. 5 tens: 50.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, base 10 and a 0 to 50 track on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: ±1 within a ten with a model, then across a ten (49 to 50, 20 to 19). Leave Kim's number until the tens change is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1 more than 29 is 30, 1 less than 40 is 39. Shows: ±1 across a ten.</li><li>1 more than 34 is 35, the ones digit changed. Shows: ±1 inside a ten and which digit.</li></ul>
<h4>Show call</h4><p>“48 is 1 more than 47, so 47 is 1 less than 48. True or false?” (True: count on one, then back one.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“1 more than ___ is ___.” “1 less than ___ is ___.”</p><h4>Support</h4><p>Ten frames, counters, base 10 and a number track on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: say the number word together, then find it; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="1 more within 20: add one counter.", say="“12 and 1 more?”", ell="Gesture “more”: add one finger. Frame: “1 more than 12 is 13.”",
        tier2="Put 12 real counters on 2 ten frames, add 1, count on from 12.", watch="Counting all from 1 again. Response: “Start at 12. Say 12, then 13.”"),
    _gd(point="Tens and ones: 34 is 3 tens 4 ones.", say="“How many tens? How many ones?”", ell="Point to a stick: “ten.” Point to a cube: “one.” Students echo.",
        tier2="Give real base 10. Count the sticks: 10, 20, 30. Then the cubes.", watch="Writing 7 (counting sticks and cubes as 7 things). Response: “Each stick is 10.”"),
    _gd(point="Count on one across a ten.", say="“What comes after 29?”", ell="Teach “after” with a right-hand point. Frame: “After 29 comes 30.”",
        tier2="Count along a number track together: 27, 28, 29 ...", watch="Saying 20 or 210. Response: “29, then a new ten: thirty.”",
        stuck="Gate: if ±1 within 20 is shaky, run the TA pre-teach (ten frames, add or take one) first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="1 more is the next number; 1 less is the number before.", ell="Pre-teach 3 words: 1 more, 1 less, before and after. Point right for after, left for before.",
                       student="“1 more than ___ is ___. 1 less than ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: show it on ten frames or base 10, then on the track.")
for p, g in zip(L["ido"], [
    _gd(point="1 more: add one counter.", say="“35 and 1 more is 36.”", student="“1 more than 35 is 36.”", ell="Point to the yellow counter: “new, 1 more.” Students echo the stem.",
        tier2="Students add 1 real counter to their own frames.", steps="1. Count the full frames: 10, 20, 30. 2. Count on: 31 to 35. 3. Add 1: 36.",
        watch="Counting all from 1 again. Response: “Count the full frames in tens, then count on.”"),
    _gd(point="1 less: take one counter away.", say="“I take 1 away. 1 less than 35 is 34.”", student="“1 less than 35 is 34.”", ell="Gesture “take away”: lift one finger off.",
        tier2="Students take 1 real counter off.", watch="Saying 36 (adding). Response: “Less means smaller. Count back: 35, 34.”"),
    _gd(point="Base 10: change a ONE, not a ten.", say="“Which digit changes? The ones.”", student="“1 less than 43 is 42. 1 more than 43 is 44.”",
        ell="Teach “ones digit” by pointing to the 3 in 43.", tier2="Students build 43 with real base 10 and move 1 cube.",
        watch="Taking a ten stick (33) or adding one (53). Response: “1 more is one small cube, not a stick.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="On a track, 1 more is 1 step right.", say="“Finger on 46. Step 1 to the right.”", student="“47 is 1 more than 46.”",
        ell="Point right and say “after”. Partners say the stem together.", tier2="Students put a counter on 46 and slide it 1 space.",
        watch="Writing 45 (stepping left). Response: “More goes this way: bigger numbers.”"),
    _gd(point="On a track, 1 less is 1 step left.", say="“1 less is 1 step which way?”", student="“38 is 1 less than 39.”",
        ell="Point left and say “before”.", tier2="Counter on 39, slide it 1 space left.", watch="Writing 40. Response: “Less is the number before.”"),
    _gd(point="At a full ten the tens digit changes: 49, 50.", say="“The yellow counter fills the frame. How many full frames?”", student="“1 more than 49 is 50.”",
        ell="Teach “full”: hands show a full box. Frame: “Now 5 tens are full.”", tier2="Fill the last square with a real counter, then count the full frames.",
        watch="Writing 40 or 410. Response: “Count the full frames: 10, 20, 30, 40, 50.”"),
    _gd(point="1 less than a ten: 20, 19.", say="“Is 1 less than 20 bigger or smaller?”", student="“1 less than 20 is 19.”",
        ell="Count back together slowly: “20, 19.”", tier2="Forced choice: “Is it 29 or 19?” Then count back on a track.",
        watch="Saying 29. Response: “Is 29 smaller than 20? Count back: 20, 19.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="1 more with ten frames.", ell="Frame: “1 more than 17 is 18.” Say it to a partner.", tier2="Put real counters on the frames and add 1.",
        steps="1. Count the full frame: 10. 2. Count on to 17. 3. Add the yellow one: 18.", tell="“Do not count from 1. Start at 10, count on.”",
        watch="Writing 17 (forgetting the new counter). Response: “Count the yellow one too.”"),
    _gd(point="1 less with ten frames.", ell="Frame: “1 less than 22 is 21.”", tier2="Take a real counter off.",
        steps="1. Count: 10, 20, 21, 22. 2. One is crossed out. 3. Count what is left: 21.", tell="“Do not count the crossed-out one.”",
        watch="Writing 23. Response: “Less is smaller. Count back.”"),
    _gd(point="Track: 1 more is right, 1 less is left.", ell="Point right: “after.” Point left: “before.”", tier2="Counter on 14, slide it each way.",
        steps="1. Find 14 (circled). 2. 1 step right: 15. 3. 1 step left: 13.", tell="“More goes right. Less goes left.”",
        watch="Mixing up the two answers. Response: “Which is bigger, 13 or 15? More is bigger.”"),
    _gd(point="★★ Table: 1 less | Number | 1 more.", ell="Read the headings aloud together: “1 less, number, 1 more.”", tier2="Use a 0 to 50 track next to the table.",
        steps="1. Read the middle number. 2. Left box: count back 1. 3. Right box: count on 1.", tell="“The middle number is the start. Left is less, right is more.”",
        watch="Writing 30 and 32 the wrong way round. Response: “Left is 1 less. Which is less?”"),
    _gd(point="★★ Base 10: draw or write 1 less and 1 more.", ell="Frame: “1 less than 38 is 37.”", tier2="Build 38 with real base 10 and move 1 cube.",
        steps="1. Count the sticks: 10, 20, 30. Count the cubes: 38. 2. 1 less: take a cube, 37. 3. 1 more: add a cube, 39.",
        tell="“Change a cube, not a stick.”", watch="Writing 28 or 48. Response: “1 cube, not 1 stick.”"),
    _gd(point="★★ No picture: count on or back one.", ell="Read each line aloud. Students say it before writing.", tier2="Give a 0 to 50 track to step on.",
        steps="1. Read: more or less? 2. More: say the next number. 3. Less: say the number before.", tell="“Look out for 10: the tens digit changes.”",
        watch="1 less than 10 is 19 or 0. Response: “10, back 1: 9.”"),
    _gd(point="★★★ A missing start: step the other way.", ell="Read “1 more than ___ is 24” as “What number has 24 after it?”", tier2="Use the track: find 24 and step back.",
        steps="1. Find the number you know on the track. 2. “1 more than ___ is 24”: step left, 23. 3. “1 less than ___ is 27”: step right, 28.",
        tell="“Start at the number you know. Step the other way.”", watch="Writing 25 for the first one. Response: “Which number has 24 after it?”",
        reveals="Can reverse the step. Skip if overloaded."),
    _gd(point="★★★ Reason with 2 clues.", ell="Read Kim's words twice. Teach “clue”.", tier2="Forced choice: point to 29, 30, 31 and test each clue.",
        steps="1. Clue 1: 3 tens, so 30s. 2. Clue 2: 1 more has 1 one. 3. 1 more than 30 is 31. Kim's number is 30.",
        tell="“Test each number with both clues.”", watch="Choosing 31 (it has 1 one). Response: “Is it 1 more than Kim's number that has 1 one?”",
        reveals="Reasons at the tens change. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="±1 across a ten: 29 to 30, 40 to 39.", reveals="30 and 39. Students who write 20, 49 or 41 need tomorrow's pre-teach.",
        ell="Read both lines aloud. Point to the track.", tier2="Read aloud; allow the track.", watch="1 less than 40 is 49. Note it; do not correct during the exit ticket."),
    _gd(point="±1 inside a ten: only the ones digit changes.", reveals="35, the ones digit. Shows which digit changes.",
        ell="Point to the tens digit and the ones digit before they start.", tier2="Read aloud; allow real base 10.",
        watch="Circling tens. Note it for tomorrow."),
]): p["guide"] = g


# ---------- Year build yb18 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note ----------
WARM4 = [
    Wm(wq("Count the cars.", group("car", 6, s=48), "{B}"), "6", "Count the cars.", "Counting", "fluency"),
    Wm(wq("What comes next? Draw it.", pattern(["tri", "circle", "tri", "circle"])), "a triangle", "What comes next in the pattern? Draw it.", "Pattern", "last term"),
    Wm(f'Circle the <b>greater</b> number.{choices([6, 9])}', "9", "Circle the greater number: 6 or 9.", "Compare", "last month"),
    Wm(wq("What number is the arrow on?", nl20(arrow=14, lo=10, hi=20, unit=42, fs=26), "{B}"), "14", "What number is the arrow on?", "Number line", "last week"),
]
NT = lambda a, b, m=None: {"k": "numbertrack", "from": a, "to": b, **({"marker": m} if m is not None else {})}
TF = lambda n: {"k": "tenframe", "count": n, "frames": 2}
BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
H = lambda *sh: {"k": "hundred", "window": [1, 50], "shade": list(sh)}
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we find 1 more than 12.", steps=["Count: 10, 11, 12.", "1 more: count on 1.", "Write 13."], tools=[TF(12)]),
        dict(intro="In this problem we count tens and ones in 34.", steps=["Count the tens: 10, 20, 30. 3 tens.", "Count the ones: 4.", "Write 3 and 4."], tools=[BU(3, 4)]),
        dict(intro="In this problem we say the number after 29.", steps=["Read 27, 28, 29.", "Count on 1: 30.", "Write 30."], tools=[NT(25, 32, 29)]),
    ],
    "ido": [
        dict(intro="In this problem we add 1 counter to 35.", steps=["Count the full frames: 10, 20, 30.", "Count on: 31 to 35.", "Add 1 counter: 36.", "Write 36."],
             tools=[{"k": "tenframe", "count": 36, "frames": 4}, BU(3, 6)], point="1 more is the next number when we count: adding 1 counter changes the ones from 5 to 6; the 3 tens stay."),
        dict(intro="In this problem we take 1 counter from 35.", steps=["Start at 35.", "Cross out 1 counter.", "Count what is left: 34.", "Write 34."], tools=[BU(3, 4), NT(30, 40, 35)]),
        dict(intro="In this problem we find 1 less and 1 more than 43.", steps=["Make 43: 4 tens, 3 ones.", "Take 1 one: 42.", "Put it back. Add 1 one: 44.", "Write 42 and 44."], tools=[BU(4, 3), NT(40, 46, 43)]),
    ],
    "wedo": [
        dict(intro="In this problem we find 1 more than 46 on a track.", steps=["Find 46.", "1 more: 1 step right.", "Write 47."], tools=[NT(43, 49, 46)]),
        dict(intro="In this problem we find 1 less than 39 on a track.", steps=["Find 39.", "1 less: 1 step left.", "Write 38."], tools=[NT(35, 41, 39)]),
        dict(intro="In this problem we find 1 more than 49.", steps=["Count 49.", "Add 1: the frame is full.", "5 full tens: 50.", "Write 50."], tools=[{"k": "tenframe", "count": 50, "frames": 5}, BU(5, 0)],
             point="1 more than 49 fills the last ten frame: 10 ones make a new ten, so the tens digit changes to 5."),
        dict(intro="In this problem we find 1 less than 20.", steps=["Start at 20: 2 full tens.", "Take 1 away.", "1 ten and 9 ones: 19.", "Write 19."], tools=[TF(20), NT(15, 22, 20)]),
    ],
    "youdo": [
        dict(intro="In this problem we add 1 to 17.", tools=[TF(18)]),
        dict(intro="In this problem we take 1 from 22.", tools=[{"k": "tenframe", "count": 22, "frames": 3}]),
        dict(intro="In this problem we find 1 more and 1 less than 14.", tools=[NT(11, 17, 14)]),
        dict(intro="In this problem we fill a 1 less, number, 1 more table.", tools=[NT(29, 33, 31), NT(43, 47, 45)]),
        dict(intro="In this problem we find 1 less and 1 more than 38.", tools=[BU(3, 8)]),
        dict(intro="In this problem we make 4 numbers.", tools=[H(26, 27, 36, 37, 40, 41)]),
        dict(intro="In this problem we find the start number.", tools=[NT(22, 28), NT(38, 44)]),
        dict(intro="In this problem we find Kim's number.", tools=[NT(28, 32)]),
    ],
    "exit": [
        dict(intro="In this problem we find 1 more and 1 less at a ten.", steps=["1 more than 29: a new ten, 30.", "1 less than 40: 39."]),
        dict(intro="In this problem we find 1 more than 34.", steps=["Add 1 cube: 35.", "The ones digit changed: 4 to 5.", "Circle ones."]),
    ],
}, WARM4, "In this lesson we will find 1 more and 1 less than a number. We count on 1 or count back 1.",
   "Touch each car once; say the pattern aloud, “triangle, circle”; find 6 and 9 on a number track; count on from 10 along the line.",
   learn=dict(intro="In this part we learn: 1 more, 1 less, before and after.",
              point="1 more is the number after: count on 1. 1 less is the number before: count back 1. Usually only the ones change."))
